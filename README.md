# AI Curriculum

How does the organization of training data influence the development of computational capabilities in language models?

AI Curriculum investigates the effects of structured educational curricula on language model learning through continued pre-training. The research examines how corpus composition, instructional sequencing, and conceptual relationships influence parameter updates, internal representations, and generalization across model architectures and scales.

## Research Questions

- How does curriculum structure influence learning during continued pre-training?
- How do internal representations change following exposure to specialized educational material?
- To what extent does acquired knowledge generalize beyond the training distribution?
- How do architecture and parameter scale influence learning outcomes?

## Model Architectures

Eight open-weight models across two model families.

| Architecture | Gemma | Llama |
|---|---|---|
| Compact dense, per-layer embeddings | E2B, E4B | — |
| Intermediate dense | 12B | 8B |
| Large dense | 31B | 70B |
| Mixture of Experts | 26B-A4B | Scout |

## Training Corpus

The initial corpus comprises openly licensed educational materials across three disciplines:

- **Linguistics** — *Analyzing Meaning: An Introduction to Semantics and Pragmatics*
- **Philosophy of Mind** — Rebus Community
- **Epistemology** — Rebus Community

## Methodology

1. Establish baseline measurements for each pretrained model.
2. Construct and tokenize the educational corpus.
3. Conduct continued pre-training using a causal language modeling objective.
4. Analyze changes in internal representations and model performance.
5. Compare learning outcomes across architectures and scales.

Initial experiments will employ QLoRA for parameter-efficient continued pre-training, with full-parameter training under consideration.

## Research Status

Experimental design and corpus development underway.