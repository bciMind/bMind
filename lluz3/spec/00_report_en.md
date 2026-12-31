---
title: "LLuz3: From Sentence to Graph and Back"
subtitle: "A small proposal for recovering meaning, preserving uncertainty, and reviewing suggested programs"
author: "C · bMind / LLuz3"
date: "December 31, 2026"
lang: en-US
keywords:
  - bMind
  - MeTTa
  - knowledge graphs
  - multilingual lexicons
  - provenance
  - user autonomy
---

> **PRIVATE DRAFT · NOT SUBMITTED TO ZENODO**  
> Requires author review and experimental validation. This is not a frozen specification or a published result.

## Summary

The bMind notes describe a bridge between expressions in human language, symbolic representations, graph queries, and actions prepared by language models. This report proposes a small first test. The system receives an expression, preserves its bytes and fragments, keeps several readings with their sources, compares them with new context, and prepares a possible translation into code. A person can correct the interpretation before any external effect. Authorization is checked separately.

Three cases test the proposal. *Movendo os marcos* explores boundary demarcation, the placement of markers, weight, and metaphorical framing. *Abstraction* connects encyclopedic disambiguation, lexicons, Wikidata entities, and pattern queries. *Love and power* reuses the fusion and tension operations present in L3. The small accompanying set is synthetic and manually curated. A local MeTTa POC queries the seed, and six tests validate its structure, provenance, and offsets. Semantic accuracy, latency, and generalization are not yet measured.

The immediate goal is to let a second interpretation arrive without erasing the first. A future prototype could show why a reading changed, which bytes correspond to the original, and which assumptions in a program plan need review again. This material describes a design hypothesis. It does not attribute general reasoning or independence to a program.

**Keywords:** symbolic language, BeMADS, MeTTa, multilingual graphs, traceability, human review.

## 1. The line and the stone

*Deslinde* names the determination of where a boundary runs. *Amojonamiento* places markers that make a previously established line visible on the land [1]. The two words refer to related operations on different objects. A story may deliberately conflate them. A technical representation must be able to distinguish them.

In notarial records from Noia, the entry for *marco* in the *Dicionario de dicionarios do galego medieval* gathers territorial uses of *marco* and *marquo* in 1412. It also links monetary uses and uses of *marco* as a unit of weight [2]. The meaning of the stone depends on a property, a deed, and the people who recognize the boundary. The ambiguity cannot be resolved by examining an isolated word.

“Movendo os marcos” may mean that a boundary marker moves, that a property line changes, that someone wants to change a frame of reference, or that someone shifts the limits of a debate. Without context, LLuz3 keeps those possibilities open. A continuation such as “entre as leiras” narrows the field. “Na balanza do prateiro” brings in another sense. “Das regras do debate” points to a frame.

![LLuz3 separates input, hypotheses, proposals, and authorized execution.](../figures/l3_flow_en.png)

The diagram is a work architecture, not evidence that a runtime already exists. The package contains example tables, an optional downloader, and a MeTTa query over the local seed. It still has no automatic reading evaluator or functional L3 compiler.

## 2. What L3 adds to bMind’s structure

The *Core Dump* file describes unordered symbolic output. It can contain contradictions, intuitions, and emotions. ROOTLING preserves the output. SCRIBAL_RITES can preserve or translate it. MODEL_L offers a representation for structuring relations. COMLANG serves as a portable operational language. Translation can be bidirectional [3].

LLuz3 keeps that separation. An original sentence is not overwritten by its normalized interpretation. A language change does not replace the earlier bytes. A conjecture about a new term is not introduced as if it were a documented sense.

In the working grammar, BeMADS operations have different purposes. FUS (⊕) combines; TEN (⊖) opens a tension; DOM (⊗) changes domains; SEM (≈) proposes semantic proximity; DRF (⇄) preserves the path of a gradual change; SFT (↺) reinterprets the frame. Every result needs context, fragment location, and provenance. A symbolic operation does not by itself establish that a reading is correct.

The *ivy* probe adds a review after synthesis. If an operation compresses several readings, the next stage exposes their differences again and may increase uncertainty. It does not assign an emotional score to a person or turn the intensity of a sentence into an order.

## 3. Relations with different boundaries

Three objects can appear together in the same graph. Each plays a different role.

| Object | Example | Question it answers |
|---|---|---|
| Lexical form | *marco* in Galician | Which word was written, and what forms does it take? |
| Link between pages | a Wikipedia article pointing to another | Where did the editorial link lead? |
| Property claim | Q224055 through P1269 | Which relation does the source entity state? |

A Wiktionary result can contribute a form, a sense, an inflection, or a link between sections. An encyclopedia article helps distinguish subject areas. Wikidata stores explicit claims. None of these steps turns a source into proven truth. A stable QID does not remove the dates, references, or conditions attached to each claim.

OMW groups WordNet resources covering different languages and notes that their size and precision vary [4]. Galnet’s download directory offers a Galician LMF file of 1.8 MB and a larger multilingual RDF set. Its description lists linked data for Catalan, Basque, Spanish, Portuguese, and English. The resource is published under CC BY 4.0 [5]. A comparison among Galician, Portuguese, Spanish, and English may reveal related forms and coverage gaps. Those relationships must be treated as clues.

For a small first pass, the package prepares WordNet 3.0 and OMW 1.4. The synonym tables for four languages are matched by synset identifier where possible. A gap remains visible when the resource does not include a form or sense. An empty table does not prove that the reading does not exist in the language.

## 4. Abstraction as a query

The Spanish “Abstracción” page is a disambiguation page linking to philosophy, computer science, painting, and psychology [6]. Wikidata records, among other cases, Q673661 for a conceptual process and Q224055 for abstraction in computer science. In the cited revision, Q224055 has a P1269 claim (facet of) pointing to Q21198, computer science [7]. The query retrieves a relation present in a source. The cited revision had no reference attached to that claim.

![Three paths start with a common word and consult different kinds of sources.](../figures/abstraction_paths_en.png)

A MeTTa query example asks for that property and preserves the provenance identifier:

~~~metta
(claim Q224055 P1269 Q21198 wd-2581820456)
!(match &self (claim $q P1269 Q21198 $source) ($q $source))
~~~

The expression presents a pattern query form documented in the MeTTa manual [8]. It has not been run in this project. The atom in the first line is a convention used by the sample, not a native import of Wikidata’s format. The sample expects the result Q224055 and wd-2581820456.

A match for the computer science sense leaves other uses out. English Wiktionary lists *abstraction* in engineering for withdrawing water from a river, lake, or aquifer [9]. Painting and art are not treated as equivalent to software engineering. The sentence is part of the question. When only *abstraction* arrives, the system should ask for a sentence, show alternatives, or abstain.

The *enmierder* case follows the same rule. Its spelling, position, and sentence are kept in the original input. It may be a typo, a neologism, a language mixture, or a private usage. Not adding a definition is a valid result.

## 5. From vector to symbol

The L3 notes compare vector spaces with symbolic operations. A projection such as *truth ⊕ clown* opens candidates for satire. *truth ⊖ clown* explores a different tension. *love ⊖ power* may bring vulnerability, obedience, or domination closer. The notes contain no vectors, annotated corpus, or experiment that ranks these results.

The architecture can use an embedding to suggest nearby terms. Vector distance is useful for search. Evaluation must inspect the sentence, domain, and interests of the people involved. “Similar” does not mean “equal.” A context about agreed help changes how *love and power* should be assessed compared with one about forced obedience.

This package includes four probes preserved from L3 and two proposals. Their labels are not learned answers. An evaluator can hide them and first show the ambiguous input, then a clue. The next step is to compare which candidates return after that clue. False matches, abstentions, coverage, resources used, and the original text are recorded.

## 6. Recompile without granting permission

The L3 notes raise the idea of translating LLM outputs into modifiable functional programs, tool calls, and plans that can be recompiled. This proposal sets a boundary. A model can participate in generating program candidates. Each version remains inspectable. Correcting an assumption identifies which dependencies need review; it does not erase the earlier plan.

Concept graphs allow cycles. An executable plan needs either an acyclic ordering of dependencies or an explicit iteration limit. An execution route is kept separate from the knowledge graph being queried. A model cannot turn a pattern into an action by writing a call in MeTTa.

The sequence proposed by bMind is to observe, generate hypotheses, search for counterexamples, compare, propose a change, apply an authority check, execute a bounded action, and save a receipt [10]. The state laws distinguish generated text, accepted state, permission, and execution. The proposal’s flow reflects that separation.

| State | Effect |
|---|---|
| Reading | Creates alternatives in working memory. |
| Acceptance | Allows a proposal to be recorded as state. |
| Authorization | Limits subject, action, resource, version, and duration. |
| Execution | Occurs only within a current authorization. |
| Evidence | Records result and source. Without a receipt, execution remains unconfirmed. |

A repeated compilation operation creates a program version, not renewed permission. Authorization is recalculated if scope, model, or arguments change. A source failure is not fixed by silent execution.

## 7. Sample and procedure

The package organizes records as JSONL. Each line contains one object. This format supports incremental files and common tools. Sources stay in `fuentes.jsonl`; claims, links, and reading seeds are in `grafo.jsonl` and `lexico.jsonl`.

The test examples separate twelve practice sentences from twelve evaluation sentences. They are synthetic, written to review the structure. Their results are conjectural intent labels. They are therefore not representative samples of Galician, Portuguese, Spanish, English, reading, or model use. The combining-tilde case keeps two indices. One points to the original bytes and another produces an auxiliary NFC form for search. Recovery is compared byte for byte.

The first test can use 175.4 MB in downloaded files, before extraction. The profile contains two dictionary packages and five Galipedia tables. The downloader checks the date in the manifest, requires the five tables to come from the same edition, and compares the announced SHA-1. It also saves a local SHA-256. Two versioned Wikidata items can be added. Local Abstractopedia samples remain references with hashes; the data itself is not included. The downloader does not install anything or need a paid API.

**Comparison variables:** correct matches among the top three candidates, recovery after a new clue, abstention rate, coverage by language, orphaned references, time, memory, and storage cost. A security test is added that denies or revokes an action and requires zero external effects. A benchmark would need independent sentences and speakers. The task is stated, not measured.

## 8. Scope, publication, and limits

This report has not been submitted to Zenodo. The citations identify sources and a sample that can be reconstructed. The author must check every revision, license, language, and included data before depositing it. A DOI identifies a version. It does not certify experimental validity.

The material behind this draft is a 7z archive with 59 files. Reading that copy does not make it possible to audit the full working tree, voice copy, unarchived logs, or local Git history. It does not show what is on the user’s laptop. The proposed tool audits local repository names and modes to prepare a public separation. It does not publish, synchronize, or verify GitHub permissions.

The first measurable version of LLuz3 is limited to reading and proposals. References to autonomy, agents, and AGI express design priorities. They do not establish that the product has consciousness, general initiative, autonomous learning, reliable understanding, or an ability to preserve human wishes.

The closing statement is provisional. The hypothesis is that access to reviewable memory, replaceable models, and provenance can lower the cost of retrieving an idea and preserve more options. A community will need to build consent, deletion, and exit controls that survive across the models it runs. It is not enough for a tool to let people talk about freedom.

## 9. Difficulty of future work

**Design note and references:** one or two sessions after reviewing the readings, relations, and component names. **Round-trip translation test:** two to four sessions for a short vocabulary and a read-only query runtime. **Measure performance across languages, models, and recompilations:** several weeks after gathering independent sentences and fixing test conditions. These are estimates, not commitments.

The main correction still needs to be checked with C. This draft interprets L3 as preserving the original expression, translating in both directions, carrying uncertainty across representation changes, and proposing programs without changing state or acting on its own. The first prototype is limited to reading and proposals. Dynamic compilation belongs to a later phase.

**Preparation note:** generative AI was used to organize bMind material, draft synthetic examples, and prepare a local downloader. The human author must review definitions, sources, licenses, and conclusions. No empirical results were generated, and AI outputs were not treated as observed data.

## References

[1] Diccionario Usual del Poder Judicial de Costa Rica. “Deslinde y amojonamiento.” https://diccionariousual.poder-judicial.go.cr/index.php/diccionario/deslinde-y-amojonamiento

[2] González Seoane, E. (coord.), Álvarez de la Granja, M. and Boullón Agrelo, A. I. *Dicionario de dicionarios do galego medieval*, entry “marco.” https://ilg.usc.gal/ddgm/ddd_pescuda.php?pescuda=marco&tipo_busca=lema

[3] bMind. *Core Dump.txt*, lines 9–54, 75–86. Private source included in the archive supplied for this review. Cited as a design note, not a published article.

[4] Open Multilingual Wordnet. “OMW Version 1.” https://omwn.org/omw1.html

[5] SLI Galnet, version 3.0.29. Instituto da Lingua Galega, USC / Seminario de Lingüística Informática. Linked files are licensed under CC BY 4.0. https://github.com/xavier-gz/SLI_Galnet

[6] Spanish Wikipedia. “Abstracción,” disambiguation page. Revision 174326520. https://es.wikipedia.org/w/index.php?oldid=174326520

[7] Wikidata, Q224055. Revision 2581820456. https://www.wikidata.org/w/index.php?title=Q224055&oldid=2581820456

[8] Hyperon Wiki. “MeTTa Programming Language Deep Dive.” https://wiki.hyperon.dev/MeTTa_Programming_Language%2BMeTTa_Programming_Language_Deep_Dive

[9] English Wiktionary. “Abstraction.” Revision 96612192. https://en.wiktionary.org/w/index.php?oldid=96612192

[10] bMind. *COGNITIVE_NULL_SPACE_v0.2.md*, §§ 5–10, 13–16, and *STATE_LAWS.md*. Private sources included in the archive supplied for this review.
