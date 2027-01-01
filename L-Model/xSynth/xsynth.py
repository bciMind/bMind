"""xSynth 001 • Early / Late. Python 3.9+ standard library, offline."""
import argparse
import copy
import hashlib
import json
import struct
import sys
import zlib
from array import array
from decimal import Decimal as D, localcontext
from pathlib import Path
from zipfile import ZipFile

# Signed fixed-point: 1.0 or one turn = Q. Angles increase clockwise from noon.
Q = 1 << 24
QUARTER = Q // 4
PI = D("3.1415926535897932384626433832795028841971693993751")
TAU = 2 * PI

def fixed(x):
    return round(D(str(x)) * Q)

def turns(radians):
    return round(D(str(radians)) * Q / TAU)

def sin_table():
    """Quarter-wave recurrence in decimal. No platform trigonometric library."""
    with localcontext() as ctx:
        ctx.prec = 48
        h = PI / 8192
        a, b = h, D(1)
        s, c = a, b
        for k in range(1, 8):
            a *= -h*h / ((2*k)*(2*k+1))
            b *= -h*h / ((2*k)*(2*k-1))
            s += a
            c += b
        x, y = D(0), D(1)
        q = []
        for _ in range(4096):
            q.append(round(x*Q))
            x, y = x*c+y*s, y*c-x*s
        top = q + [Q] + q[:0:-1]
        return top + [-i for i in top] + [0]

TABLE = sin_table()

def sinq(t):
    i = (t >> 10) & 16383
    a = TABLE[i]
    return a + (((TABLE[i+1]-a)*(t & 1023)) >> 10)

def modulation(cfg, samples):
    raw = cfg['text'].encode('utf-8')
    if not raw or len(raw)>25:
        raise ValueError('Usa de 1 a 25 bytes UTF-8.')
    ps = cfg['primes']
    phi = (1+D(5).sqrt()) / 2
    eps = 1/(phi*D(cfg['epsilon_divisor']))
    off_r = turns(-PI-phi) + QUARTER  # cos
    off_i = turns(-PI-eps)
    phases = [(raw[i%len(raw)] << 16) for i in range(len(ps))]
    u, v = [], []
    for t in samples:
        angles = [p*t+phase for p,phase in zip(ps, phases)]
        u.append(sum(sinq(a+off_r) for a in angles)//len(ps))
        v.append(sum(sinq(a+off_i) for a in angles)//len(ps))
    return u, v

def layer(cfg, sign, t, u, v):
    size = cfg['pixels']
    plane = array('I', [0]) * (size*size)
    petals = cfg['petals']
    offset = 0 if sign==1 else turns(cfg['copper_offset_rad'])
    twist = turns(cfg['L'])
    base = [petals*x for x in t]
    for ring in cfg['rings']:
        count, gain = ring['strands'], ring['gain']
        r0, r1, r2, r3, ru = map(fixed, ring['radius'])
        m2, m3 = ring['harmonics']
        add = turns(ring['harmonic_offset_rad'])
        a1, av = map(turns, ring['angle_rad'])
        drift = fixed(ring['drift'])
        slope = (1+ring['invert_radius']*2) % 4
        radial = [r0+((ru*z)>>24) for z in u]
        angular = [x+((av*z)>>24) for x,z in zip(t,v)]
        for j in range(count):
            h = j*Q//(count-1)
            shift = sign*twist*(h-Q//2)//Q + offset
            turn = sign*h*drift//Q
            d2 = sign*h+add+QUARTER
            d3 = QUARTER-h
            for i,b in enumerate(base):
                w = b+shift
                r = radial[i]+((r1*sinq(w+slope*QUARTER)+r2*sinq(m2*b+d2)
                                 +r3*sinq(m3*b+d3))>>24)
                theta = angular[i]+((a1*sinq(w+turn))>>24)
                # Subpixel precision 1/256. Pixel (0,0) is top left.
                x = (size-1)*128 + ((size*r*sinq(theta))>>41)
                y = (size-1)*128 - ((size*r*sinq(theta+QUARTER))>>41)
                xx, yy = x>>8, y>>8
                if not (0 <= xx < size-1 and 0 <= yy < size-1):
                    raise ValueError('Trazo fuera del lienzo. Reduce los radios.')
                ix = xx+size*yy
                dx, dy = x&255, y&255
                gx, gy = gain*(256-dy), gain*dy
                plane[ix] += (256-dx)*gx
                plane[ix+1] += dx*gx
                plane[ix+size] += (256-dx)*gy
                plane[ix+size+1] += dx*gy
    return plane

def render(cfg):
    n, m = cfg['pixels'], cfg['samples']
    if not (64 <= n <= 4096 and 64 <= m <= 65536):
        raise ValueError('Resolución fuera del rango de la demo.')
    t = [i*Q//m for i in range(m)]
    u,v = modulation(cfg,t)
    left = layer(cfg,1,t,u,v)
    right = layer(cfg,-1,t,u,v)
    # Optical density in steps of 1/1024, exponential response.
    tables = []
    step = (-D(1)/1024).exp()
    for floor, cyan, copper in zip(cfg['background'],cfg['cyan'],cfg['copper']):
        a, b = round(D(str(cyan))*1024), round(D(str(copper))*1024)
        scale = D(255-floor)
        lut = bytearray()
        for _ in range(8192):
            lut.append(255-round(scale))
            scale *= step
        tables.append((a,b,lut))
    rgb = bytearray(n*n*3)
    for channel,(a,b,lut) in enumerate(tables):
        rgb[channel::3] = bytes(lut[min(8191,(x*a+y*b)>>22)] for x,y in zip(left,right))
    return bytes(rgb)

def png(rgb,n):
    """Fixed stored DEFLATE blocks make the PNG byte-identical across zlib versions."""
    def be(x):
        return struct.pack('>I',x)
    def chunk(tag,body):
        return be(len(body))+tag+body+be(zlib.crc32(tag+body))
    rows = b''.join(b'\0'+rgb[k:k+3*n] for k in range(0,len(rgb),3*n))
    z = bytearray(b'\x78\x01')
    for i in range(0,len(rows),65535):
        block = rows[i:i+65535]
        z += struct.pack('<BHH',int(i+len(block)==len(rows)),len(block),65535-len(block))
        z += block
    z += be(zlib.adler32(rows))
    return (b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',be(n)*2+bytes([8,2,0,0,0]))
            +chunk(b'IDAT',z)+chunk(b'IEND',b''))

def digest(data):
    return hashlib.sha256(data).hexdigest()

def bundled(name):
    archive = getattr(globals().get('__loader__'), 'archive', None)
    if archive:
        with ZipFile(archive) as z:
            return z.read(name)
    return Path(__file__).with_name(name).read_bytes()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest',type=Path,help='Receta JSON externa')
    p.add_argument('--text',help='Nueva semilla de 1 a 25 bytes UTF-8')
    p.add_argument('--out',type=Path,help='Directorio de salida')
    p.add_argument('--variant',action='store_true',help='Crear otra versión con parámetros modificados')
    args = p.parse_args()
    ref = json.loads(args.manifest.read_bytes() if args.manifest else bundled('manifest.json'))
    cfg = copy.deepcopy(ref['parameters'])
    variant = args.text is not None or args.variant
    if args.text is not None:
        cfg['text'] = args.text
    out = args.out or Path('xSynth-variant' if variant else 'xSynth-001')
    if ref['algorithm']!='xsynth-weave/1':
        p.error('Versión de algoritmo desconocida.')
    code = digest(bundled('xsynth.py'))
    if not variant and code!=ref['sha256']['xsynth.py']:
        p.error('El generador difiere del registrado en el manifiesto.')
    print('xSynth ·',repr(cfg['text']),'·',cfg['pixels'],'px',flush=True)
    with localcontext() as ctx:
        ctx.prec = 40
        pixels = render(cfg)
    image = png(pixels,cfg['pixels'])
    sums = {'xsynth.py':code,'RGB8':digest(pixels),'weave.png':digest(image)}
    if not variant and sums!=ref['sha256']:
        p.error('No coincide el SHA-256. No se ha escrito nada.')
    if variant:
        ref['title']='xSynth · variant'
    ref['parameters'],ref['sha256'] = cfg,sums
    data = (json.dumps(ref,ensure_ascii=False,indent=2)+'\n').encode()
    outputs = {out/'weave.png':image,out/'manifest.json':data}
    out.mkdir(parents=True,exist_ok=True)
    for f,body in outputs.items():
        if f.exists() and f.read_bytes()!=body:
            p.error(f'{f} ya existe con otro contenido. Cambia --out.')
    for f,body in outputs.items():
        if not f.exists():
            with f.open('xb') as stream:
                stream.write(body)
        if f.read_bytes()!=body:
            raise OSError(f'Fallo de verificación en {f}')
    print('Variante creada' if variant else 'OK · generador, RGB y PNG coinciden con el manifiesto')
    print(sums['weave.png'],out/'weave.png')
    print(out/'manifest.json')

if __name__=='__main__':
    main()
