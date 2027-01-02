use burn::record::{NamedMpkFileRecorder,FullPrecisionSettings};
use burn::{
    module::{Module,AutodiffModule},
    nn::{conv::{Conv1d,Conv1dConfig},Embedding,EmbeddingConfig},
    optim::{AdamWConfig,GradientsParams,Optimizer},
    backend::Autodiff,
    tensor::{activation::{relu,log_softmax},backend::Backend,Int,Tensor,TensorData},
};
use std::{env,fs::File,io::{Read,Seek,SeekFrom},time::Instant};

#[cfg(feature="gpu")]
type Base = burn::backend::Wgpu;
#[cfg(not(feature="gpu"))]
type Base = burn::backend::NdArray<f32>;
type Train = Autodiff<Base>;
const D:[usize;9]=[1,2,4,8,24,64,128,256,429];
const CH:[usize;10]=[256,24,24,24,48,48,48,96,96,96];

#[derive(Module,Debug)]
struct By3<B:Backend>{
    embed:Embedding<B>,
    layers:Vec<Conv1d<B>>,
    head:Conv1d<B>,
}
impl<B:Backend> By3<B>{
    fn new(device:&B::Device)->Self{
        Self{
            embed:EmbeddingConfig::new(256,256).init(device),
            layers:D.iter().enumerate().map(|(i,&d)|
                Conv1dConfig::new(CH[i],CH[i+1],3).with_dilation(d).init(device)
            ).collect(),
            head:Conv1dConfig::new(96,256,1).init(device),
        }
    }
    fn hidden(&self,ids:Tensor<B,2,Int>)->Tensor<B,3>{
        let mut x=self.embed.forward(ids).swap_dims(1,2);
        for layer in &self.layers{
            let [b,c,_]=x.dims();
            let zeros=Tensor::<B,3>::zeros([b,c,2*layer.dilation],&x.device());
            x=relu(layer.forward(Tensor::cat(vec![zeros,x],2)));
        }
        x
    }
    fn forward(&self,ids:Tensor<B,2,Int>)->Tensor<B,3>{
        self.head.forward(self.hidden(ids)).swap_dims(1,2)
    }
    fn loss(&self,bytes:&[u8],b:usize,t:usize,device:&B::Device)->Tensor<B,1>{
        assert_eq!(bytes.len(),b*t+1);
        let ids=|s:&[u8]| Tensor::<B,2,Int>::from_data(
            TensorData::new(s.iter().map(|&x|x as i32).collect::<Vec<_>>(),[b,t]),device);
        let logits=self.forward(ids(&bytes[..b*t])).reshape([b*t,256]);
        let target=ids(&bytes[1..]).reshape([b*t,1]);
        log_softmax(logits,1).gather(1,target).mean().neg()
    }
}
fn bpb<B:Backend>(loss:Tensor<B,1>)->f32{
    let v=loss.into_data().to_vec::<f32>().unwrap()[0]/std::f32::consts::LN_2;
    assert!(v.is_finite(),"non-finite loss");
    v
}
fn probe(args:&[String]){
    type Cpu=burn::backend::NdArray<f32>;
    let dev=Default::default();
    let rec=NamedMpkFileRecorder::<FullPrecisionSettings>::default();
    let net=By3::<Cpu>::new(&dev).load_file(args[2].as_str(),&rec,&dev).unwrap();
    let mut vectors=Vec::new();
    for word in &args[3..]{
        let n=word.len();
        assert!((1..=1833).contains(&n));
        let ids=Tensor::<Cpu,2,Int>::from_data(TensorData::new(
            word.bytes().map(i32::from).collect::<Vec<_>>(),[1,n]),&dev);
        let x=net.hidden(ids).into_data().to_vec::<f32>().unwrap();
        let v:Vec<f32>=x.chunks_exact(n).map(|row|row.iter().sum::<f32>()/n as f32).collect();
        let norm=v.iter().map(|a|a*a).sum::<f32>().sqrt();
        assert!(norm>0.0);
        println!("{word:?} mean96={v:?}");
        vectors.push(v.iter().map(|x|x/norm).collect::<Vec<_>>());
    }
    for (i,v) in vectors.iter().enumerate().skip(1){
        println!("cos({:?},{:?})={:.6}",args[3],args[3+i],v.iter().zip(&vectors[0]).map(|(a,b)|a*b).sum::<f32>());
    }
}
fn main(){
    let args:Vec<String>=env::args().collect();
    if args.get(1).map(String::as_str)==Some("probe"){assert!(args.len()>=4);return probe(&args);}
    let dir=std::path::PathBuf::from(env::var("RUN_DIR").expect("set RUN_DIR"));
    let rec=NamedMpkFileRecorder::<FullPrecisionSettings>::default();
    let pause=env::var("PAUSE_MS").unwrap_or("100".into()).parse::<u64>().unwrap();
    assert!(args.len()>=2,"by3-1833 FILE [steps batch length seed]");
    let arg=|i:usize,default:usize|args.get(i).map(|v|v.parse::<usize>().unwrap()).unwrap_or(default);
    let (steps,b,t,seed)=(arg(2,2),arg(3,1),arg(4,64),arg(5,33));
    assert!(steps>0 && (1..=48).contains(&b) && (1..=1833).contains(&t));
    let n=b*t;
    let mut f=File::open(&args[1]).expect("corpus");
    let len=f.metadata().unwrap().len() as usize;
    let split=len/10*9;
    let vb=((len-split).saturating_sub(1)/t).min(4);
    assert!(vb>0 && split>n,"corpus too small");
    let mut val=vec![0u8;vb*t+1];
    f.seek(SeekFrom::Start(split as u64)).unwrap();
    f.read_exact(&mut val).unwrap();
    let mut buf=vec![0u8;n+1];
    let device=Default::default();
    Train::seed(&device,seed as u64);
    let mut net=By3::<Train>::new(&device);
    assert_eq!(net.num_params(),199160);
    println!("pid={}",std::process::id());
    if let Ok(files)=std::fs::read_dir("/proc/self/fd"){for fd in files.flatten(){if let Ok(p)=std::fs::read_link(fd.path()){if p.starts_with("/dev/dri") || p.to_string_lossy().starts_with("/dev/nvidia"){println!("device_fd={}",p.display());}}}}
    println!("device={device:?} pause_ms={pause}");
    if let Ok(p)=env::var("WEIGHTS"){
        net=net.load_file(p.clone(),&rec,&device).unwrap();
        println!("warm_start={p} fresh optimizer and sampling");
    }
    let mut opt=AdamWConfig::new().init::<Train,By3<Train>>();
    println!("file={} backend={} params={} steps={steps} batch={b} length={t} seed={seed} split={split} val_targets={}",args[1],Train::name(&device),net.num_params(),vb*t);
    let valid=|m:&By3<Train>|{
        let model=m.valid();
        (0..vb).map(|i|bpb(model.loss(&val[i*t..=(i+1)*t],1,t,&device))).sum::<f32>()/vb as f32
    };
    println!("step=0 val_bpb={:.5}",valid(&net));
    let mut state=seed as u64;
    let start=Instant::now();
    for step in 1..=steps{
        state=state.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);
        let offset=(state%(split-n) as u64) as u64;
        f.seek(SeekFrom::Start(offset)).unwrap();
        f.read_exact(&mut buf).unwrap();
        let loss=net.loss(&buf,b,t,&device);
        let log=step<=3 || step%10==0 || step==steps;
        let train=bpb(loss.clone());
        let grads=GradientsParams::from_grads(loss.backward(),&net);
        net=opt.step(0.001*(step.min(100) as f64/100.0),net,grads);
        if log {
            let elapsed=start.elapsed().as_secs_f64();
            println!("step={step} train_bpb={train:.5} elapsed={elapsed:.2}s eta_min={:.1}",elapsed*(steps-step) as f64/step as f64/60.);
        }
        let stop=dir.join("STOP").exists();
        if step==1 || step%100==0 || step==steps || stop {
            let path=dir.join(format!("step-{step:07}"));
            net.valid().save_file(path.clone(),&rec).expect("save weights");
            let score=valid(&net);
            if step==1 {
                let restored=By3::<Base>::new(&device).load_file(path.clone(),&rec,&device).unwrap();
                let again=(0..vb).map(|i|bpb(restored.loss(&val[i*t..=(i+1)*t],1,t,&device))).sum::<f32>()/vb as f32;
                assert!((score-again).abs()<0.001,"reload mismatch");
                println!("reload OK");
            }
            println!("saved={} step={step} val_bpb={score:.6} targets_s={:.1}",path.display(),step as f64*n as f64/start.elapsed().as_secs_f64());
            if stop { break; }
        }
        if pause>0 {std::thread::sleep(std::time::Duration::from_millis(pause));}
    }
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn coverage(){
        let mut span=1;
        for d in D {assert!(d<=span); span+=2*d;}
        assert_eq!(span,1833);
    }
    #[test]
    fn causal(){
        type B=burn::backend::NdArray<f32>;
        let dev=Default::default();
        let net=By3::<B>::new(&dev);
        assert_eq!(net.num_params(),199160);
        let x=Tensor::<B,2,Int>::from_data([[0,1,255,2,3,4],[0,1,255,7,8,9]],&dev);
        let y=net.forward(x);
        assert_eq!(y.dims(),[2,6,256]);
        let prefix=|i:usize|y.clone().slice([i..i+1,0..3,0..256]).into_data().to_vec::<f32>().unwrap();
        assert_eq!(prefix(0),prefix(1));
    }
}
