# Chunking Test Result

**Input:** `NIPS-2017-attention-is-all-you-need-Paper.pdf`

**Parent chunks:** 57

**Child chunks:** 230

---

# Parent 1

**Parent ID:** `23ce108c-ecb3-4a07-893a-36276eea54c7`

**Characters:** 732

**Children:** 1

## Parent Content

```text
## Attention Is All You Need

| Ashish Vaswani ∗ Google Brain avaswani@google.com   | Noam Shazeer ∗ Google Brain noam@google.com                   | Niki Parmar ∗ Google Research nikip@google.com       | Jakob Uszkoreit ∗ Google Research usz@google.com     |
|-----------------------------------------------------|---------------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|
| Llion Jones ∗ Google Research llion@google.com      | Aidan N. Gomez ∗ † University of Toronto aidan@cs.toronto.edu | Łukasz Kaiser ∗ Google Brain lukaszkaiser@google.com | Łukasz Kaiser ∗ Google Brain lukaszkaiser@google.com |

## Abstract
```

## Children

### Child 1

**Child ID:** `28e7d5fd-e910-49af-9077-034fa06d2211`

**Characters:** 732

```text
## Attention Is All You Need

| Ashish Vaswani ∗ Google Brain avaswani@google.com   | Noam Shazeer ∗ Google Brain noam@google.com                   | Niki Parmar ∗ Google Research nikip@google.com       | Jakob Uszkoreit ∗ Google Research usz@google.com     |
|-----------------------------------------------------|---------------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|
| Llion Jones ∗ Google Research llion@google.com      | Aidan N. Gomez ∗ † University of Toronto aidan@cs.toronto.edu | Łukasz Kaiser ∗ Google Brain lukaszkaiser@google.com | Łukasz Kaiser ∗ Google Brain lukaszkaiser@google.com |

## Abstract
```

---

# Parent 2

**Parent ID:** `854efc17-86c2-4781-9160-31aef9fc47b3`

**Characters:** 987

**Children:** 4

## Parent Content

```text
## Abstract

The dominant sequence transduction models are based on complex recurrent or convolutional neural networks that include an encoder and a decoder. The best performing models also connect the encoder and decoder through an attention mechanism. We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely. Experiments on two machine translation tasks show these models to be superior in quality while being more parallelizable and requiring significantly less time to train. Our model achieves 28.4 BLEU on the WMT 2014 Englishto-German translation task, improving over the existing best results, including ensembles, by over 2 BLEU. On the WMT 2014 English-to-French translation task, our model establishes a new single-model state-of-the-art BLEU score of 41.0 after training for 3.5 days on eight GPUs, a small fraction of the training costs of the best models from the literature.
```

## Children

### Child 1

**Child ID:** `615ab393-977a-4460-bb5f-d09f0a1ac1f7`

**Characters:** 253

```text
## Abstract

The dominant sequence transduction models are based on complex recurrent or convolutional neural networks that include an encoder and a decoder. The best performing models also connect the encoder and decoder through an attention mechanism.
```

### Child 2

**Child ID:** `c3fb001b-d552-44c5-a71c-6daaefa3c48e`

**Characters:** 154

```text
We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely.
```

### Child 3

**Child ID:** `aa780fec-388f-4b53-9ee7-ea1adcecaa84`

**Characters:** 168

```text
Experiments on two machine translation tasks show these models to be superior in quality while being more parallelizable and requiring significantly less time to train.
```

### Child 4

**Child ID:** `4667e290-0c92-4cc6-89b6-d2935d4162c1`

**Characters:** 409

```text
Our model achieves 28.4 BLEU on the WMT 2014 Englishto-German translation task, improving over the existing best results, including ensembles, by over 2 BLEU. On the WMT 2014 English-to-French translation task, our model establishes a new single-model state-of-the-art BLEU score of 41.0 after training for 3.5 days on eight GPUs, a small fraction of the training costs of the best models from the literature.
```

---

# Parent 3

**Parent ID:** `0d4fea70-1092-41ca-9fef-d417c4ea179d`

**Characters:** 435

**Children:** 1

## Parent Content

```text
## 1 Introduction

Recurrent neural networks, long short-term memory [12] and gated recurrent [7] neural networks in particular, have been firmly established as state of the art approaches in sequence modeling and transduction problems such as language modeling and machine translation [29, 2, 5]. Numerous efforts have since continued to push the boundaries of recurrent language models and encoder-decoder architectures [31, 21, 13].
```

## Children

### Child 1

**Child ID:** `07d2af71-d7df-47df-ace9-0b779ceea2e1`

**Characters:** 435

```text
## 1 Introduction

Recurrent neural networks, long short-term memory [12] and gated recurrent [7] neural networks in particular, have been firmly established as state of the art approaches in sequence modeling and transduction problems such as language modeling and machine translation [29, 2, 5]. Numerous efforts have since continued to push the boundaries of recurrent language models and encoder-decoder architectures [31, 21, 13].
```

---

# Parent 4

**Parent ID:** `d2c63f48-ffa1-4674-a1c1-6bacd8ef378a`

**Characters:** 991

**Children:** 6

## Parent Content

```text
∗ Equal contribution. Listing order is random. Jakob proposed replacing RNNs with self-attention and started the effort to evaluate this idea. Ashish, with Illia, designed and implemented the first Transformer models and has been crucially involved in every aspect of this work. Noam proposed scaled dot-product attention, multi-head attention and the parameter-free position representation and became the other person involved in nearly every detail. Niki designed, implemented, tuned and evaluated countless model variants in our original codebase and tensor2tensor. Llion also experimented with novel model variants, was responsible for our initial codebase, and efficient inference and visualizations. Lukasz and Aidan spent countless long days designing various parts of and implementing tensor2tensor, replacing our earlier codebase, greatly improving results and massively accelerating our research.

† Work performed while at Google Brain.

‡ Work performed while at Google Research.
```

## Children

### Child 1

**Child ID:** `34d87930-b70c-4fb3-a65c-3311543b3b7a`

**Characters:** 21

```text
∗ Equal contribution.
```

### Child 2

**Child ID:** `3522320e-f120-4ba3-ab31-092cfbfa5969`

**Characters:** 24

```text
Listing order is random.
```

### Child 3

**Child ID:** `df16f1ec-8592-45d5-8c4e-f8c0f8eb9985`

**Characters:** 95

```text
Jakob proposed replacing RNNs with self-attention and started the effort to evaluate this idea.
```

### Child 4

**Child ID:** `5e3c2ace-71e8-43fc-862d-0eab003b3b6b`

**Characters:** 425

```text
Ashish, with Illia, designed and implemented the first Transformer models and has been crucially involved in every aspect of this work. Noam proposed scaled dot-product attention, multi-head attention and the parameter-free position representation and became the other person involved in nearly every detail. Niki designed, implemented, tuned and evaluated countless model variants in our original codebase and tensor2tensor.
```

### Child 5

**Child ID:** `f591eba7-5bdb-4ad2-9f5a-c2205179decd`

**Characters:** 377

```text
Llion also experimented with novel model variants, was responsible for our initial codebase, and efficient inference and visualizations. Lukasz and Aidan spent countless long days designing various parts of and implementing tensor2tensor, replacing our earlier codebase, greatly improving results and massively accelerating our research. † Work performed while at Google Brain.
```

### Child 6

**Child ID:** `ed3fc918-97c7-4069-b808-38c038e5a13b`

**Characters:** 42

```text
‡ Work performed while at Google Research.
```

---

# Parent 5

**Parent ID:** `f69b5956-d0dd-4ee1-8287-aa0a48447668`

**Characters:** 845

**Children:** 4

## Parent Content

```text
† Work performed while at Google Brain.

‡ Work performed while at Google Research.

Recurrent models typically factor computation along the symbol positions of the input and output sequences. Aligning the positions to steps in computation time, they generate a sequence of hidden states h t , as a function of the previous hidden state h t -1 and the input for position t . This inherently sequential nature precludes parallelization within training examples, which becomes critical at longer sequence lengths, as memory constraints limit batching across examples. Recent work has achieved significant improvements in computational efficiency through factorization tricks [18] and conditional computation [26], while also improving model performance in case of the latter. The fundamental constraint of sequential computation, however, remains.
```

## Children

### Child 1

**Child ID:** `2b52206e-fd0a-4caa-86ff-bb00ff67136d`

**Characters:** 39

```text
† Work performed while at Google Brain.
```

### Child 2

**Child ID:** `8c4dfc22-a30a-4c6a-83cf-18c8ee56dec8`

**Characters:** 150

```text
‡ Work performed while at Google Research. Recurrent models typically factor computation along the symbol positions of the input and output sequences.
```

### Child 3

**Child ID:** `ee8d3bf7-44a2-4618-8e39-bf5c0c7ccb79`

**Characters:** 372

```text
Aligning the positions to steps in computation time, they generate a sequence of hidden states h t , as a function of the previous hidden state h t -1 and the input for position t . This inherently sequential nature precludes parallelization within training examples, which becomes critical at longer sequence lengths, as memory constraints limit batching across examples.
```

### Child 4

**Child ID:** `764a419d-4d3e-4fb9-8e3d-f23f8b25292a`

**Characters:** 279

```text
Recent work has achieved significant improvements in computational efficiency through factorization tricks [18] and conditional computation [26], while also improving model performance in case of the latter. The fundamental constraint of sequential computation, however, remains.
```

---

# Parent 6

**Parent ID:** `1e4f8784-52a0-4f1a-8bac-dc97d1c3c606`

**Characters:** 748

**Children:** 3

## Parent Content

```text
Attention mechanisms have become an integral part of compelling sequence modeling and transduction models in various tasks, allowing modeling of dependencies without regard to their distance in the input or output sequences [2, 16]. In all but a few cases [22], however, such attention mechanisms are used in conjunction with a recurrent network.

In this work we propose the Transformer, a model architecture eschewing recurrence and instead relying entirely on an attention mechanism to draw global dependencies between input and output. The Transformer allows for significantly more parallelization and can reach a new state of the art in translation quality after being trained for as little as twelve hours on eight P100 GPUs.

## 2 Background
```

## Children

### Child 1

**Child ID:** `1aedcdc4-3318-45e0-8345-b78f8e3baa68`

**Characters:** 346

```text
Attention mechanisms have become an integral part of compelling sequence modeling and transduction models in various tasks, allowing modeling of dependencies without regard to their distance in the input or output sequences [2, 16]. In all but a few cases [22], however, such attention mechanisms are used in conjunction with a recurrent network.
```

### Child 2

**Child ID:** `5aff76b1-4a07-4783-9831-2c0134e67547`

**Characters:** 383

```text
In this work we propose the Transformer, a model architecture eschewing recurrence and instead relying entirely on an attention mechanism to draw global dependencies between input and output. The Transformer allows for significantly more parallelization and can reach a new state of the art in translation quality after being trained for as little as twelve hours on eight P100 GPUs.
```

### Child 3

**Child ID:** `7c7eee45-22b8-4e93-b7fd-dd735751f5b8`

**Characters:** 15

```text
## 2 Background
```

---

# Parent 7

**Parent ID:** `8f70bd51-d9d0-43c4-8344-d202c419e4a2`

**Characters:** 842

**Children:** 3

## Parent Content

```text
## 2 Background

The goal of reducing sequential computation also forms the foundation of the Extended Neural GPU [20], ByteNet [15] and ConvS2S [8], all of which use convolutional neural networks as basic building block, computing hidden representations in parallel for all input and output positions. In these models, the number of operations required to relate signals from two arbitrary input or output positions grows in the distance between positions, linearly for ConvS2S and logarithmically for ByteNet. This makes it more difficult to learn dependencies between distant positions [11]. In the Transformer this is reduced to a constant number of operations, albeit at the cost of reduced effective resolution due to averaging attention-weighted positions, an effect we counteract with Multi-Head Attention as described in section 3.2.
```

## Children

### Child 1

**Child ID:** `4452fa6b-371e-4486-a8f5-09e3a7e2dcca`

**Characters:** 511

```text
## 2 Background

The goal of reducing sequential computation also forms the foundation of the Extended Neural GPU [20], ByteNet [15] and ConvS2S [8], all of which use convolutional neural networks as basic building block, computing hidden representations in parallel for all input and output positions. In these models, the number of operations required to relate signals from two arbitrary input or output positions grows in the distance between positions, linearly for ConvS2S and logarithmically for ByteNet.
```

### Child 2

**Child ID:** `bc66b6e7-4b0d-4ddf-a518-11b76c7ff3cd`

**Characters:** 82

```text
This makes it more difficult to learn dependencies between distant positions [11].
```

### Child 3

**Child ID:** `e7b4befc-e607-4174-977a-1ca1cccd5f48`

**Characters:** 247

```text
In the Transformer this is reduced to a constant number of operations, albeit at the cost of reduced effective resolution due to averaging attention-weighted positions, an effect we counteract with Multi-Head Attention as described in section 3.2.
```

---

# Parent 8

**Parent ID:** `b311572c-492e-4428-a912-098bbce8c003`

**Characters:** 987

**Children:** 3

## Parent Content

```text
Self-attention, sometimes called intra-attention is an attention mechanism relating different positions of a single sequence in order to compute a representation of the sequence. Self-attention has been used successfully in a variety of tasks including reading comprehension, abstractive summarization, textual entailment and learning task-independent sentence representations [4, 22, 23, 19].

End-to-end memory networks are based on a recurrent attention mechanism instead of sequencealigned recurrence and have been shown to perform well on simple-language question answering and language modeling tasks [28].

To the best of our knowledge, however, the Transformer is the first transduction model relying entirely on self-attention to compute representations of its input and output without using sequencealigned RNNs or convolution. In the following sections, we will describe the Transformer, motivate self-attention and discuss its advantages over models such as [14, 15] and [8].
```

## Children

### Child 1

**Child ID:** `80d86e02-f657-47fd-b5fd-1e3a2ca4d4d1`

**Characters:** 393

```text
Self-attention, sometimes called intra-attention is an attention mechanism relating different positions of a single sequence in order to compute a representation of the sequence. Self-attention has been used successfully in a variety of tasks including reading comprehension, abstractive summarization, textual entailment and learning task-independent sentence representations [4, 22, 23, 19].
```

### Child 2

**Child ID:** `54b0a038-ff4a-4719-a3c9-950358a3e055`

**Characters:** 441

```text
End-to-end memory networks are based on a recurrent attention mechanism instead of sequencealigned recurrence and have been shown to perform well on simple-language question answering and language modeling tasks [28]. To the best of our knowledge, however, the Transformer is the first transduction model relying entirely on self-attention to compute representations of its input and output without using sequencealigned RNNs or convolution.
```

### Child 3

**Child ID:** `42c3ba46-2c09-4df7-8f4b-5eeff3072874`

**Characters:** 149

```text
In the following sections, we will describe the Transformer, motivate self-attention and discuss its advantages over models such as [14, 15] and [8].
```

---

# Parent 9

**Parent ID:** `22b29cf7-408d-4292-8158-ac9006038adc`

**Characters:** 773

**Children:** 4

## Parent Content

```text
## 3 Model Architecture

Most competitive neural sequence transduction models have an encoder-decoder structure [5, 2, 29]. Here, the encoder maps an input sequence of symbol representations ( x 1 , ..., x n ) to a sequence of continuous representations z = ( z 1 , ..., z n ) . Given z , the decoder then generates an output sequence ( y 1 , ..., y m ) of symbols one element at a time. At each step the model is auto-regressive [9], consuming the previously generated symbols as additional input when generating the next.

The Transformer follows this overall architecture using stacked self-attention and point-wise, fully connected layers for both the encoder and decoder, shown in the left and right halves of Figure 1, respectively.

## 3.1 Encoder and Decoder Stacks
```

## Children

### Child 1

**Child ID:** `8ab643f1-6151-4871-be90-48df50bb2faf`

**Characters:** 278

```text
## 3 Model Architecture

Most competitive neural sequence transduction models have an encoder-decoder structure [5, 2, 29]. Here, the encoder maps an input sequence of symbol representations ( x 1 , ..., x n ) to a sequence of continuous representations z = ( z 1 , ..., z n ) .
```

### Child 2

**Child ID:** `3e5178b1-3016-4f30-9776-3489a933d848`

**Characters:** 108

```text
Given z , the decoder then generates an output sequence ( y 1 , ..., y m ) of symbols one element at a time.
```

### Child 3

**Child ID:** `65a3c9b7-a01f-4353-9d95-7b996fd91940`

**Characters:** 349

```text
At each step the model is auto-regressive [9], consuming the previously generated symbols as additional input when generating the next. The Transformer follows this overall architecture using stacked self-attention and point-wise, fully connected layers for both the encoder and decoder, shown in the left and right halves of Figure 1, respectively.
```

### Child 4

**Child ID:** `2de5f594-c1ce-46e1-9d36-73d7e2232652`

**Characters:** 33

```text
## 3.1 Encoder and Decoder Stacks
```

---

# Parent 10

**Parent ID:** `ad772cb2-b427-4868-82cd-1347c30127c9`

**Characters:** 929

**Children:** 6

## Parent Content

```text
## 3.1 Encoder and Decoder Stacks

Encoder: The encoder is composed of a stack of N = 6 identical layers. Each layer has two sub-layers. The first is a multi-head self-attention mechanism, and the second is a simple, positionwise fully connected feed-forward network. We employ a residual connection [10] around each of the two sub-layers, followed by layer normalization [1]. That is, the output of each sub-layer is LayerNorm( x +Sublayer( x )) , where Sublayer( x ) is the function implemented by the sub-layer itself. To facilitate these residual connections, all sub-layers in the model, as well as the embedding layers, produce outputs of dimension d model = 512 .

Figure 1: The Transformer - model architecture.



### Image OCR 1

**Page:** 3

LLاآ٥
F'it ١ 8؛ :i! =
= ٥٢،،،
٦٧٦٥ ١٧٥
٥٢١٥٢٦
٦I٢7٥
م ،
معاا و0ه
i5.01.ا
١٠١٧٥ Hدعn
٧ووو
٨٦٦٢٢٠٦٢
C4Lت
ذ١ الذه
9 ٢4٠ 1i4';
Encuanب
٥٨،٥
٥
٢٢ ٥٢٥،٦٥
EThdTn
؟١٣:٢
03|03
؟٢٦ ١٦وون
```

## Children

### Child 1

**Child ID:** `8a603717-c73e-472c-a09a-f1f97e56a48a`

**Characters:** 136

```text
## 3.1 Encoder and Decoder Stacks

Encoder: The encoder is composed of a stack of N = 6 identical layers. Each layer has two sub-layers.
```

### Child 2

**Child ID:** `42c8449c-e11f-4e06-86a5-ee9e6efafe88`

**Characters:** 239

```text
The first is a multi-head self-attention mechanism, and the second is a simple, positionwise fully connected feed-forward network. We employ a residual connection [10] around each of the two sub-layers, followed by layer normalization [1].
```

### Child 3

**Child ID:** `4a5dcef0-224c-4d39-8396-e6664457755f`

**Characters:** 293

```text
That is, the output of each sub-layer is LayerNorm( x +Sublayer( x )) , where Sublayer( x ) is the function implemented by the sub-layer itself. To facilitate these residual connections, all sub-layers in the model, as well as the embedding layers, produce outputs of dimension d model = 512 .
```

### Child 4

**Child ID:** `3b8ad96f-92a6-436f-8069-07990065659e`

**Characters:** 47

```text
Figure 1: The Transformer - model architecture.
```

### Child 5

**Child ID:** `2f737896-76e1-4308-8044-bd538b5b0f17`

**Characters:** 49

```text
### Image OCR 1

**Page:** 3

LLاآ٥
F'it ١ 8؛ :i!
```

### Child 6

**Child ID:** `e1505cc2-48f2-41d1-9aa0-fc6dcbc974c6`

**Characters:** 156

```text
=
= ٥٢،،،
٦٧٦٥ ١٧٥
٥٢١٥٢٦
٦I٢7٥
م ،
معاا و0ه
i5.01.ا
١٠١٧٥ Hدعn
٧ووو
٨٦٦٢٢٠٦٢
C4Lت
ذ١ الذه
9 ٢4٠ 1i4';
Encuanب
٥٨،٥
٥
٢٢ ٥٢٥،٦٥
EThdTn
؟١٣:٢
03|03
؟٢٦ ١٦وون
```

---

# Parent 11

**Parent ID:** `851c6843-7fd5-43bc-bedf-1998c17ab386`

**Characters:** 704

**Children:** 4

## Parent Content

```text
Decoder: The decoder is also composed of a stack of N = 6 identical layers. In addition to the two sub-layers in each encoder layer, the decoder inserts a third sub-layer, which performs multi-head attention over the output of the encoder stack. Similar to the encoder, we employ residual connections around each of the sub-layers, followed by layer normalization. We also modify the self-attention sub-layer in the decoder stack to prevent positions from attending to subsequent positions. This masking, combined with fact that the output embeddings are offset by one position, ensures that the predictions for position i can depend only on the known outputs at positions less than i .

## 3.2 Attention
```

## Children

### Child 1

**Child ID:** `95d77ed6-7c93-4f4d-ab5d-ee46aa8eb2c3`

**Characters:** 245

```text
Decoder: The decoder is also composed of a stack of N = 6 identical layers. In addition to the two sub-layers in each encoder layer, the decoder inserts a third sub-layer, which performs multi-head attention over the output of the encoder stack.
```

### Child 2

**Child ID:** `55568cd9-3022-49b0-92f8-7b940d6ecb7d`

**Characters:** 118

```text
Similar to the encoder, we employ residual connections around each of the sub-layers, followed by layer normalization.
```

### Child 3

**Child ID:** `9ca04da4-8839-4aea-b62b-f6d9fa3e4d39`

**Characters:** 321

```text
We also modify the self-attention sub-layer in the decoder stack to prevent positions from attending to subsequent positions. This masking, combined with fact that the output embeddings are offset by one position, ensures that the predictions for position i can depend only on the known outputs at positions less than i .
```

### Child 4

**Child ID:** `ced2ce9e-87ac-4461-b8dd-97f57cd01a10`

**Characters:** 16

```text
## 3.2 Attention
```

---

# Parent 12

**Parent ID:** `4fe0080c-f435-4ba8-9127-3e7667e399de`

**Characters:** 888

**Children:** 4

## Parent Content

```text
## 3.2 Attention

An attention function can be described as mapping a query and a set of key-value pairs to an output, where the query, keys, values, and output are all vectors. The output is computed as a weighted sum of the values, where the weight assigned to each value is computed by a compatibility function of the query with the corresponding key.

## 3.2.1 Scaled Dot-Product Attention

We call our particular attention "Scaled Dot-Product Attention" (Figure 2). The input consists of queries and keys of dimension d k , and values of dimension d v . We compute the dot products of the

## Scaled Dot-Product Attention



### Image OCR 2

**Page:** 4

بلا
قفتن
&
تن



Figure 2: (left) Scaled Dot-Product Attention. (right) Multi-Head Attention consists of several attention layers running in parallel.



### Image OCR 3

**Page:** 4

٠،٨ ١ ١ ١٢١٠٦٠ ٦
٨٢٨٨ ٤٨
'٤5 ٥٢٦٣٦٨٨٨٦ ١٠٥ ٦
```

## Children

### Child 1

**Child ID:** `ca540841-9594-4c21-86e3-793f6a2844a6`

**Characters:** 177

```text
## 3.2 Attention

An attention function can be described as mapping a query and a set of key-value pairs to an output, where the query, keys, values, and output are all vectors.
```

### Child 2

**Child ID:** `9d76779a-8142-4002-b851-c43eadb731c9`

**Characters:** 291

```text
The output is computed as a weighted sum of the values, where the weight assigned to each value is computed by a compatibility function of the query with the corresponding key. ## 3.2.1 Scaled Dot-Product Attention

We call our particular attention "Scaled Dot-Product Attention" (Figure 2).
```

### Child 3

**Child ID:** `6fa7a267-3952-4ebe-94cd-2e221abaacc0`

**Characters:** 339

```text
The input consists of queries and keys of dimension d k , and values of dimension d v . We compute the dot products of the

## Scaled Dot-Product Attention



### Image OCR 2

**Page:** 4

بلا
قفتن
&
تن



Figure 2: (left) Scaled Dot-Product Attention. (right) Multi-Head Attention consists of several attention layers running in parallel.
```

### Child 4

**Child ID:** `7d045d38-8f6e-453e-b4dd-f83afae0e081`

**Characters:** 74

```text
### Image OCR 3

**Page:** 4

٠،٨ ١ ١ ١٢١٠٦٠ ٦
٨٢٨٨ ٤٨
'٤5 ٥٢٦٣٦٨٨٨٦ ١٠٥ ٦
```

---

# Parent 13

**Parent ID:** `2c03a361-d100-447d-b384-ef21aac2ccd9`

**Characters:** 976

**Children:** 4

## Parent Content

```text
### Image OCR 3

**Page:** 4

٠،٨ ١ ١ ١٢١٠٦٠ ٦
٨٢٨٨ ٤٨
'٤5 ٥٢٦٣٦٨٨٨٦ ١٠٥ ٦



query with all keys, divide each by √ d k , and apply a softmax function to obtain the weights on the values.

In practice, we compute the attention function on a set of queries simultaneously, packed together into a matrix Q . The keys and values are also packed together into matrices K and V . We compute the matrix of outputs as:

<!-- formula-not-decoded -->

The two most commonly used attention functions are additive attention [2], and dot-product (multiplicative) attention. Dot-product attention is identical to our algorithm, except for the scaling factor of 1 √ d k . Additive attention computes the compatibility function using a feed-forward network with a single hidden layer. While the two are similar in theoretical complexity, dot-product attention is much faster and more space-efficient in practice, since it can be implemented using highly optimized matrix multiplication code.
```

## Children

### Child 1

**Child ID:** `72e7b88e-8bcc-4907-8742-2454af5613a3`

**Characters:** 304

```text
### Image OCR 3

**Page:** 4

٠،٨ ١ ١ ١٢١٠٦٠ ٦
٨٢٨٨ ٤٨
'٤5 ٥٢٦٣٦٨٨٨٦ ١٠٥ ٦



query with all keys, divide each by √ d k , and apply a softmax function to obtain the weights on the values. In practice, we compute the attention function on a set of queries simultaneously, packed together into a matrix Q .
```

### Child 2

**Child ID:** `bfcc7e78-856f-46b3-989f-2616dde0620e`

**Characters:** 255

```text
The keys and values are also packed together into matrices K and V . We compute the matrix of outputs as:

<!-- formula-not-decoded -->

The two most commonly used attention functions are additive attention [2], and dot-product (multiplicative) attention.
```

### Child 3

**Child ID:** `fcba78e0-5090-4262-8f29-65e410cec94e`

**Characters:** 95

```text
Dot-product attention is identical to our algorithm, except for the scaling factor of 1 √ d k .
```

### Child 4

**Child ID:** `0ca654b8-fe75-43bf-8814-24738e9cafa7`

**Characters:** 318

```text
Additive attention computes the compatibility function using a feed-forward network with a single hidden layer. While the two are similar in theoretical complexity, dot-product attention is much faster and more space-efficient in practice, since it can be implemented using highly optimized matrix multiplication code.
```

---

# Parent 14

**Parent ID:** `0cd00af7-fb53-43e3-995b-c81440733fe5`

**Characters:** 966

**Children:** 4

## Parent Content

```text
While for small values of d k the two mechanisms perform similarly, additive attention outperforms dot product attention without scaling for larger values of d k [3]. We suspect that for large values of d k , the dot products grow large in magnitude, pushing the softmax function into regions where it has extremely small gradients 4 . To counteract this effect, we scale the dot products by 1 √ d k .

## 3.2.2 Multi-Head Attention

Instead of performing a single attention function with d model-dimensional keys, values and queries, we found it beneficial to linearly project the queries, keys and values h times with different, learned linear projections to d k , d k and d v dimensions, respectively. On each of these projected versions of queries, keys and values we then perform the attention function in parallel, yielding d v -dimensional output values. These are concatenated and once again projected, resulting in the final values, as depicted in Figure 2.
```

## Children

### Child 1

**Child ID:** `f2113a3e-2a3e-4751-bc93-abff9c2ddf3a`

**Characters:** 335

```text
While for small values of d k the two mechanisms perform similarly, additive attention outperforms dot product attention without scaling for larger values of d k [3]. We suspect that for large values of d k , the dot products grow large in magnitude, pushing the softmax function into regions where it has extremely small gradients 4 .
```

### Child 2

**Child ID:** `94592cee-d5d6-4a55-9ecc-73c20417b26d`

**Characters:** 65

```text
To counteract this effect, we scale the dot products by 1 √ d k .
```

### Child 3

**Child ID:** `34e65705-6be8-49bf-9baa-9402385cc8d4`

**Characters:** 458

```text
## 3.2.2 Multi-Head Attention

Instead of performing a single attention function with d model-dimensional keys, values and queries, we found it beneficial to linearly project the queries, keys and values h times with different, learned linear projections to d k , d k and d v dimensions, respectively. On each of these projected versions of queries, keys and values we then perform the attention function in parallel, yielding d v -dimensional output values.
```

### Child 4

**Child ID:** `b941c235-1ce1-4860-bfbf-73feb207f044`

**Characters:** 104

```text
These are concatenated and once again projected, resulting in the final values, as depicted in Figure 2.
```

---

# Parent 15

**Parent ID:** `ef0ca230-c152-4dd9-a833-d49234218f94`

**Characters:** 983

**Children:** 6

## Parent Content

```text
Multi-head attention allows the model to jointly attend to information from different representation subspaces at different positions. With a single attention head, averaging inhibits this.

4 To illustrate why the dot products get large, assume that the components of q and k are independent random variables with mean 0 and variance 1 . Then their dot product, q · k = ∑ d k i =1 q i k i , has mean 0 and variance d k .

<!-- formula-not-decoded -->

Where the projections are parameter matrices W Q i ∈ R d model × d k , W i K ∈ R d model × d k , W V i ∈ R d model × d v and W O ∈ R hd v × d model .

In this work we employ h = 8 parallel attention layers, or heads. For each of these we use d k = d v = d model /h = 64 . Due to the reduced dimension of each head, the total computational cost is similar to that of single-head attention with full dimensionality.

## 3.2.3 Applications of Attention in our Model

The Transformer uses multi-head attention in three different ways:
```

## Children

### Child 1

**Child ID:** `d95a92f8-1938-4997-b40e-32bd8c4cf532`

**Characters:** 134

```text
Multi-head attention allows the model to jointly attend to information from different representation subspaces at different positions.
```

### Child 2

**Child ID:** `64b3b297-f463-4805-af9d-da4778dd03a4`

**Characters:** 54

```text
With a single attention head, averaging inhibits this.
```

### Child 3

**Child ID:** `714ff7df-733f-4d38-96f6-e1c474bb5d61`

**Characters:** 230

```text
4 To illustrate why the dot products get large, assume that the components of q and k are independent random variables with mean 0 and variance 1 . Then their dot product, q · k = ∑ d k i =1 q i k i , has mean 0 and variance d k .
```

### Child 4

**Child ID:** `9897ea7d-249d-4e8a-b645-85b82fc1ac56`

**Characters:** 245

```text
<!-- formula-not-decoded -->

Where the projections are parameter matrices W Q i ∈ R d model × d k , W i K ∈ R d model × d k , W V i ∈ R d model × d v and W O ∈ R hd v × d model . In this work we employ h = 8 parallel attention layers, or heads.
```

### Child 5

**Child ID:** `e87de227-3411-4a28-aeab-abea28bf6b23`

**Characters:** 54

```text
For each of these we use d k = d v = d model /h = 64 .
```

### Child 6

**Child ID:** `ac18566f-d4b6-4a08-8a15-416c287c91e5`

**Characters:** 257

```text
Due to the reduced dimension of each head, the total computational cost is similar to that of single-head attention with full dimensionality. ## 3.2.3 Applications of Attention in our Model

The Transformer uses multi-head attention in three different ways:
```

---

# Parent 16

**Parent ID:** `bf71d83b-8986-4e0c-b89a-0b184f1f2e18`

**Characters:** 656

**Children:** 4

## Parent Content

```text
- In "encoder-decoder attention" layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. This allows every position in the decoder to attend over all positions in the input sequence. This mimics the typical encoder-decoder attention mechanisms in sequence-to-sequence models such as [31, 2, 8].
- The encoder contains self-attention layers. In a self-attention layer all of the keys, values and queries come from the same place, in this case, the output of the previous layer in the encoder. Each position in the encoder can attend to all positions in the previous layer of the encoder.
```

## Children

### Child 1

**Child ID:** `38a23bac-e922-4efd-807e-7d4f15500eca`

**Characters:** 252

```text
- In "encoder-decoder attention" layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. This allows every position in the decoder to attend over all positions in the input sequence.
```

### Child 2

**Child ID:** `a1c80101-be5a-4f9c-9fd9-3794e50693ee`

**Characters:** 111

```text
This mimics the typical encoder-decoder attention mechanisms in sequence-to-sequence models such as [31, 2, 8].
```

### Child 3

**Child ID:** `d7689f05-7990-43ab-b78a-ce6b79eaae03`

**Characters:** 45

```text
- The encoder contains self-attention layers.
```

### Child 4

**Child ID:** `dd5f54fe-e1e9-4caa-b66f-bf720d1d53d5`

**Characters:** 245

```text
In a self-attention layer all of the keys, values and queries come from the same place, in this case, the output of the previous layer in the encoder. Each position in the encoder can attend to all positions in the previous layer of the encoder.
```

---

# Parent 17

**Parent ID:** `2ca5b04d-3ce7-4f66-a46d-ab9ea99130ed`

**Characters:** 446

**Children:** 3

## Parent Content

```text
- Similarly, self-attention layers in the decoder allow each position in the decoder to attend to all positions in the decoder up to and including that position. We need to prevent leftward information flow in the decoder to preserve the auto-regressive property. We implement this inside of scaled dot-product attention by masking out (setting to -∞ ) all values in the input of the softmax which correspond to illegal connections. See Figure 2.
```

## Children

### Child 1

**Child ID:** `f592a428-e755-411e-a3ac-6244ba2250a2`

**Characters:** 161

```text
- Similarly, self-attention layers in the decoder allow each position in the decoder to attend to all positions in the decoder up to and including that position.
```

### Child 2

**Child ID:** `f7f6693a-a2df-4d3f-8f21-d9565045a2e5`

**Characters:** 270

```text
We need to prevent leftward information flow in the decoder to preserve the auto-regressive property. We implement this inside of scaled dot-product attention by masking out (setting to -∞ ) all values in the input of the softmax which correspond to illegal connections.
```

### Child 3

**Child ID:** `a3385ee7-a3bf-4301-bd75-0fda3f140050`

**Characters:** 13

```text
See Figure 2.
```

---

# Parent 18

**Parent ID:** `d63bb29c-59f6-431c-9205-74aa50e8b017`

**Characters:** 688

**Children:** 4

## Parent Content

```text
## 3.3 Position-wise Feed-Forward Networks

In addition to attention sub-layers, each of the layers in our encoder and decoder contains a fully connected feed-forward network, which is applied to each position separately and identically. This consists of two linear transformations with a ReLU activation in between.

<!-- formula-not-decoded -->

While the linear transformations are the same across different positions, they use different parameters from layer to layer. Another way of describing this is as two convolutions with kernel size 1. The dimensionality of input and output is d model = 512 , and the inner-layer has dimensionality d ff = 2048 .

## 3.4 Embeddings and Softmax
```

## Children

### Child 1

**Child ID:** `eb21f685-c618-4ebd-824b-be31f27c7d3e`

**Characters:** 316

```text
## 3.3 Position-wise Feed-Forward Networks

In addition to attention sub-layers, each of the layers in our encoder and decoder contains a fully connected feed-forward network, which is applied to each position separately and identically. This consists of two linear transformations with a ReLU activation in between.
```

### Child 2

**Child ID:** `4fb275c0-67eb-47b4-9fb7-3b4d178624dc`

**Characters:** 154

```text
<!-- formula-not-decoded -->

While the linear transformations are the same across different positions, they use different parameters from layer to layer.
```

### Child 3

**Child ID:** `539b2822-04bf-43f0-9883-879b317715fe`

**Characters:** 73

```text
Another way of describing this is as two convolutions with kernel size 1.
```

### Child 4

**Child ID:** `60db0a7a-ee58-46dc-ab51-37f105392f11`

**Characters:** 140

```text
The dimensionality of input and output is d model = 512 , and the inner-layer has dimensionality d ff = 2048 . ## 3.4 Embeddings and Softmax
```

---

# Parent 19

**Parent ID:** `faa15836-9e8c-4bd0-b476-e9d140d98ac2`

**Characters:** 558

**Children:** 3

## Parent Content

```text
## 3.4 Embeddings and Softmax

Similarly to other sequence transduction models, we use learned embeddings to convert the input tokens and output tokens to vectors of dimension d model. We also use the usual learned linear transformation and softmax function to convert the decoder output to predicted next-token probabilities. In our model, we share the same weight matrix between the two embedding layers and the pre-softmax linear transformation, similar to [24]. In the embedding layers, we multiply those weights by √ d model.

## 3.5 Positional Encoding
```

## Children

### Child 1

**Child ID:** `5a2af8cb-f9d9-4074-a70c-a3d154a3a61b`

**Characters:** 465

```text
## 3.4 Embeddings and Softmax

Similarly to other sequence transduction models, we use learned embeddings to convert the input tokens and output tokens to vectors of dimension d model. We also use the usual learned linear transformation and softmax function to convert the decoder output to predicted next-token probabilities. In our model, we share the same weight matrix between the two embedding layers and the pre-softmax linear transformation, similar to [24].
```

### Child 2

**Child ID:** `0e8c26c1-18f2-4b69-bedb-d25eba90b686`

**Characters:** 64

```text
In the embedding layers, we multiply those weights by √ d model.
```

### Child 3

**Child ID:** `d36d201a-5e3f-417b-9a3c-92974cd1e16a`

**Characters:** 26

```text
## 3.5 Positional Encoding
```

---

# Parent 20

**Parent ID:** `41c62e39-60df-4e19-b9fd-fa1849725bc8`

**Characters:** 836

**Children:** 4

## Parent Content

```text
## 3.5 Positional Encoding

Since our model contains no recurrence and no convolution, in order for the model to make use of the order of the sequence, we must inject some information about the relative or absolute position of the tokens in the sequence. To this end, we add "positional encodings" to the input embeddings at the bottoms of the encoder and decoder stacks. The positional encodings have the same dimension d model as the embeddings, so that the two can be summed. There are many choices of positional encodings, learned and fixed [8].

Table 1: Maximum path lengths, per-layer complexity and minimum number of sequential operations for different layer types. n is the sequence length, d is the representation dimension, k is the kernel size of convolutions and r the size of the neighborhood in restricted self-attention.
```

## Children

### Child 1

**Child ID:** `507c8e6f-2646-4f2e-b521-0ce1b1e820bd`

**Characters:** 371

```text
## 3.5 Positional Encoding

Since our model contains no recurrence and no convolution, in order for the model to make use of the order of the sequence, we must inject some information about the relative or absolute position of the tokens in the sequence. To this end, we add "positional encodings" to the input embeddings at the bottoms of the encoder and decoder stacks.
```

### Child 2

**Child ID:** `ce317cdd-871f-42b0-8ee8-458bc23c43a0`

**Characters:** 106

```text
The positional encodings have the same dimension d model as the embeddings, so that the two can be summed.
```

### Child 3

**Child ID:** `97ba339c-3045-40be-9055-3dce57ec7e68`

**Characters:** 70

```text
There are many choices of positional encodings, learned and fixed [8].
```

### Child 4

**Child ID:** `52f25e2e-48ee-4b38-b2bd-92e2a11a3baf`

**Characters:** 285

```text
Table 1: Maximum path lengths, per-layer complexity and minimum number of sequential operations for different layer types. n is the sequence length, d is the representation dimension, k is the kernel size of convolutions and r the size of the neighborhood in restricted self-attention.
```

---

# Parent 21

**Parent ID:** `10e902b3-f01b-457e-9282-c3bfc8286bd1`

**Characters:** 775

**Children:** 1

## Parent Content

```text
| Layer Type                  | Complexity per Layer   | Sequential Operations   | Maximum Path Length   |
|-----------------------------|------------------------|-------------------------|-----------------------|
| Self-Attention              | O ( n 2 · d )          | O (1)                   | O (1)                 |
| Recurrent                   | O ( n · d 2 )          | O ( n )                 | O ( n )               |
| Convolutional               | O ( k · n · d 2 )      | O (1)                   | O ( log k ( n ))      |
| Self-Attention (restricted) | O ( r · n · d )        | O (1)                   | O ( n/r )             |

In this work, we use sine and cosine functions of different frequencies:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->
```

## Children

### Child 1

**Child ID:** `c4fb7ce6-d362-4939-812c-a9125d798591`

**Characters:** 775

```text
| Layer Type                  | Complexity per Layer   | Sequential Operations   | Maximum Path Length   |
|-----------------------------|------------------------|-------------------------|-----------------------|
| Self-Attention              | O ( n 2 · d )          | O (1)                   | O (1)                 |
| Recurrent                   | O ( n · d 2 )          | O ( n )                 | O ( n )               |
| Convolutional               | O ( k · n · d 2 )      | O (1)                   | O ( log k ( n ))      |
| Self-Attention (restricted) | O ( r · n · d )        | O (1)                   | O ( n/r )             |

In this work, we use sine and cosine functions of different frequencies:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->
```

---

# Parent 22

**Parent ID:** `cace0d50-3540-4a39-99ed-8a0f7859163e`

**Characters:** 885

**Children:** 4

## Parent Content

```text
In this work, we use sine and cosine functions of different frequencies:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

where pos is the position and i is the dimension. That is, each dimension of the positional encoding corresponds to a sinusoid. The wavelengths form a geometric progression from 2 π to 10000 · 2 π . We chose this function because we hypothesized it would allow the model to easily learn to attend by relative positions, since for any fixed offset k , PE pos + k can be represented as a linear function of PE pos .

We also experimented with using learned positional embeddings [8] instead, and found that the two versions produced nearly identical results (see Table 3 row (E)). We chose the sinusoidal version because it may allow the model to extrapolate to sequence lengths longer than the ones encountered during training.

## 4 Why Self-Attention
```

## Children

### Child 1

**Child ID:** `9a2a5d49-c901-4879-83b9-b992b170795c`

**Characters:** 332

```text
In this work, we use sine and cosine functions of different frequencies:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

where pos is the position and i is the dimension. That is, each dimension of the positional encoding corresponds to a sinusoid. The wavelengths form a geometric progression from 2 π to 10000 · 2 π .
```

### Child 2

**Child ID:** `c3c002a6-b5b0-4c82-9296-e468467adf42`

**Characters:** 214

```text
We chose this function because we hypothesized it would allow the model to easily learn to attend by relative positions, since for any fixed offset k , PE pos + k can be represented as a linear function of PE pos .
```

### Child 3

**Child ID:** `f2c8e316-52c0-4421-be8e-f44471a56f0d`

**Characters:** 163

```text
We also experimented with using learned positional embeddings [8] instead, and found that the two versions produced nearly identical results (see Table 3 row (E)).
```

### Child 4

**Child ID:** `0ce87d8b-c9da-42ac-a59d-e954d5719efb`

**Characters:** 171

```text
We chose the sinusoidal version because it may allow the model to extrapolate to sequence lengths longer than the ones encountered during training. ## 4 Why Self-Attention
```

---

# Parent 23

**Parent ID:** `783f2ced-462e-4f76-ab2d-5a5b8171a6bd`

**Characters:** 645

**Children:** 3

## Parent Content

```text
## 4 Why Self-Attention

In this section we compare various aspects of self-attention layers to the recurrent and convolutional layers commonly used for mapping one variable-length sequence of symbol representations ( x 1 , ..., x n ) to another sequence of equal length ( z 1 , ..., z n ) , with x i , z i ∈ R d , such as a hidden layer in a typical sequence transduction encoder or decoder. Motivating our use of self-attention we consider three desiderata.

One is the total computational complexity per layer. Another is the amount of computation that can be parallelized, as measured by the minimum number of sequential operations required.
```

## Children

### Child 1

**Child ID:** `8c1da738-0d7d-4884-9ecf-fd8b12fa699c`

**Characters:** 459

```text
## 4 Why Self-Attention

In this section we compare various aspects of self-attention layers to the recurrent and convolutional layers commonly used for mapping one variable-length sequence of symbol representations ( x 1 , ..., x n ) to another sequence of equal length ( z 1 , ..., z n ) , with x i , z i ∈ R d , such as a hidden layer in a typical sequence transduction encoder or decoder. Motivating our use of self-attention we consider three desiderata.
```

### Child 2

**Child ID:** `1ce8314f-9f15-41a8-82e6-c15553d047d6`

**Characters:** 52

```text
One is the total computational complexity per layer.
```

### Child 3

**Child ID:** `da42d848-169b-401d-ae75-161b926b8427`

**Characters:** 131

```text
Another is the amount of computation that can be parallelized, as measured by the minimum number of sequential operations required.
```

---

# Parent 24

**Parent ID:** `141862f4-b2c7-4e83-aaaf-eee9ae6351be`

**Characters:** 610

**Children:** 3

## Parent Content

```text
The third is the path length between long-range dependencies in the network. Learning long-range dependencies is a key challenge in many sequence transduction tasks. One key factor affecting the ability to learn such dependencies is the length of the paths forward and backward signals have to traverse in the network. The shorter these paths between any combination of positions in the input and output sequences, the easier it is to learn long-range dependencies [11]. Hence we also compare the maximum path length between any two input and output positions in networks composed of the different layer types.
```

## Children

### Child 1

**Child ID:** `f4a3fb5c-38de-43e0-b1c3-523fde83c33a`

**Characters:** 318

```text
The third is the path length between long-range dependencies in the network. Learning long-range dependencies is a key challenge in many sequence transduction tasks. One key factor affecting the ability to learn such dependencies is the length of the paths forward and backward signals have to traverse in the network.
```

### Child 2

**Child ID:** `b6702e0a-4b12-4ec2-9208-6e46ebf734c7`

**Characters:** 151

```text
The shorter these paths between any combination of positions in the input and output sequences, the easier it is to learn long-range dependencies [11].
```

### Child 3

**Child ID:** `7cc5ebc9-1c59-43dd-a784-f1af336764f6`

**Characters:** 139

```text
Hence we also compare the maximum path length between any two input and output positions in networks composed of the different layer types.
```

---

# Parent 25

**Parent ID:** `79054b29-f805-4fbb-9ac6-f9a07c0e9c0a`

**Characters:** 890

**Children:** 3

## Parent Content

```text
As noted in Table 1, a self-attention layer connects all positions with a constant number of sequentially executed operations, whereas a recurrent layer requires O ( n ) sequential operations. In terms of computational complexity, self-attention layers are faster than recurrent layers when the sequence length n is smaller than the representation dimensionality d , which is most often the case with sentence representations used by state-of-the-art models in machine translations, such as word-piece [31] and byte-pair [25] representations. To improve computational performance for tasks involving very long sequences, self-attention could be restricted to considering only a neighborhood of size r in the input sequence centered around the respective output position. This would increase the maximum path length to O ( n/r ) . We plan to investigate this approach further in future work.
```

## Children

### Child 1

**Child ID:** `ed9d7b18-ccaa-4608-81c3-14d6d1d4e0f5`

**Characters:** 770

```text
As noted in Table 1, a self-attention layer connects all positions with a constant number of sequentially executed operations, whereas a recurrent layer requires O ( n ) sequential operations. In terms of computational complexity, self-attention layers are faster than recurrent layers when the sequence length n is smaller than the representation dimensionality d , which is most often the case with sentence representations used by state-of-the-art models in machine translations, such as word-piece [31] and byte-pair [25] representations. To improve computational performance for tasks involving very long sequences, self-attention could be restricted to considering only a neighborhood of size r in the input sequence centered around the respective output position.
```

### Child 2

**Child ID:** `d24135ee-5dc8-4d12-8a17-c1cfe558dc9a`

**Characters:** 58

```text
This would increase the maximum path length to O ( n/r ) .
```

### Child 3

**Child ID:** `1f4a5c8a-80a0-4511-b0a7-f0b0c032669b`

**Characters:** 60

```text
We plan to investigate this approach further in future work.
```

---

# Parent 26

**Parent ID:** `4daf67c9-97c6-49c8-ac71-877f21d59571`

**Characters:** 748

**Children:** 3

## Parent Content

```text
A single convolutional layer with kernel width k &lt; n does not connect all pairs of input and output positions. Doing so requires a stack of O ( n/k ) convolutional layers in the case of contiguous kernels, or O ( log k ( n )) in the case of dilated convolutions [15], increasing the length of the longest paths between any two positions in the network. Convolutional layers are generally more expensive than recurrent layers, by a factor of k . Separable convolutions [6], however, decrease the complexity considerably, to O ( k · n · d + n · d 2 ) . Even with k = n , however, the complexity of a separable convolution is equal to the combination of a self-attention layer and a point-wise feed-forward layer, the approach we take in our model.
```

## Children

### Child 1

**Child ID:** `2a5308e5-4d6b-4635-990a-c22847aedbfd`

**Characters:** 447

```text
A single convolutional layer with kernel width k &lt; n does not connect all pairs of input and output positions. Doing so requires a stack of O ( n/k ) convolutional layers in the case of contiguous kernels, or O ( log k ( n )) in the case of dilated convolutions [15], increasing the length of the longest paths between any two positions in the network. Convolutional layers are generally more expensive than recurrent layers, by a factor of k .
```

### Child 2

**Child ID:** `f5166b20-dd56-403c-a92e-69c4fd483f07`

**Characters:** 105

```text
Separable convolutions [6], however, decrease the complexity considerably, to O ( k · n · d + n · d 2 ) .
```

### Child 3

**Child ID:** `9119b2a2-da19-4676-8203-e19a6c6aeb6b`

**Characters:** 194

```text
Even with k = n , however, the complexity of a separable convolution is equal to the combination of a self-attention layer and a point-wise feed-forward layer, the approach we take in our model.
```

---

# Parent 27

**Parent ID:** `aa8cf50a-5ed4-41da-964e-e1993df611bf`

**Characters:** 460

**Children:** 3

## Parent Content

```text
As side benefit, self-attention could yield more interpretable models. We inspect attention distributions from our models and present and discuss examples in the appendix. Not only do individual attention heads clearly learn to perform different tasks, many appear to exhibit behavior related to the syntactic and semantic structure of the sentences.

## 5 Training

This section describes the training regime for our models.

## 5.1 Training Data and Batching
```

## Children

### Child 1

**Child ID:** `bef24681-d340-422d-b4cc-ecf7d0fd9eea`

**Characters:** 70

```text
As side benefit, self-attention could yield more interpretable models.
```

### Child 2

**Child ID:** `7022ad1d-8bfa-46f5-803f-80100c58d3fd`

**Characters:** 353

```text
We inspect attention distributions from our models and present and discuss examples in the appendix. Not only do individual attention heads clearly learn to perform different tasks, many appear to exhibit behavior related to the syntactic and semantic structure of the sentences. ## 5 Training

This section describes the training regime for our models.
```

### Child 3

**Child ID:** `b5317cd5-e72b-447e-b9c0-9ae4d2e1c2ef`

**Characters:** 33

```text
## 5.1 Training Data and Batching
```

---

# Parent 28

**Parent ID:** `1a516396-4da9-44e1-b404-219f4641f59c`

**Characters:** 729

**Children:** 4

## Parent Content

```text
## 5 Training

This section describes the training regime for our models.

## 5.1 Training Data and Batching

We trained on the standard WMT 2014 English-German dataset consisting of about 4.5 million sentence pairs. Sentences were encoded using byte-pair encoding [3], which has a shared sourcetarget vocabulary of about 37000 tokens. For English-French, we used the significantly larger WMT 2014 English-French dataset consisting of 36M sentences and split tokens into a 32000 word-piece vocabulary [31]. Sentence pairs were batched together by approximate sequence length. Each training batch contained a set of sentence pairs containing approximately 25000 source tokens and 25000 target tokens.

## 5.2 Hardware and Schedule
```

## Children

### Child 1

**Child ID:** `f6c7c53a-4789-49a2-b071-e606aba031a5`

**Characters:** 334

```text
## 5 Training

This section describes the training regime for our models. ## 5.1 Training Data and Batching

We trained on the standard WMT 2014 English-German dataset consisting of about 4.5 million sentence pairs. Sentences were encoded using byte-pair encoding [3], which has a shared sourcetarget vocabulary of about 37000 tokens.
```

### Child 2

**Child ID:** `8f202ffe-e65c-4467-b980-3905002b403c`

**Characters:** 170

```text
For English-French, we used the significantly larger WMT 2014 English-French dataset consisting of 36M sentences and split tokens into a 32000 word-piece vocabulary [31].
```

### Child 3

**Child ID:** `247091b3-2770-4af8-8ecd-b3075e65e5fb`

**Characters:** 68

```text
Sentence pairs were batched together by approximate sequence length.
```

### Child 4

**Child ID:** `c30df458-0179-4656-a2d6-c448a44deb83`

**Characters:** 152

```text
Each training batch contained a set of sentence pairs containing approximately 25000 source tokens and 25000 target tokens. ## 5.2 Hardware and Schedule
```

---

# Parent 29

**Parent ID:** `e2898707-48f9-4554-bc6c-ebb97995b364`

**Characters:** 950

**Children:** 7

## Parent Content

```text
## 5.2 Hardware and Schedule

We trained our models on one machine with 8 NVIDIA P100 GPUs. For our base models using the hyperparameters described throughout the paper, each training step took about 0.4 seconds. We trained the base models for a total of 100,000 steps or 12 hours. For our big models,(described on the bottom line of table 3), step time was 1.0 seconds. The big models were trained for 300,000 steps (3.5 days).

## 5.3 Optimizer

We used the Adam optimizer [17] with β 1 = 0 . 9 , β 2 = 0 . 98 and ϵ = 10 -9 . We varied the learning rate over the course of training, according to the formula:

<!-- formula-not-decoded -->

This corresponds to increasing the learning rate linearly for the first warmup \_ steps training steps, and decreasing it thereafter proportionally to the inverse square root of the step number. We used warmup \_ steps = 4000 .

## 5.4 Regularization

We employ three types of regularization during training:
```

## Children

### Child 1

**Child ID:** `9f14ece6-dcb6-463c-944b-1c07cda2c439`

**Characters:** 212

```text
## 5.2 Hardware and Schedule

We trained our models on one machine with 8 NVIDIA P100 GPUs. For our base models using the hyperparameters described throughout the paper, each training step took about 0.4 seconds.
```

### Child 2

**Child ID:** `3a285ec6-2f81-44ac-9673-3eff7b26c0fa`

**Characters:** 157

```text
We trained the base models for a total of 100,000 steps or 12 hours. For our big models,(described on the bottom line of table 3), step time was 1.0 seconds.
```

### Child 3

**Child ID:** `b2ea26ed-8513-41b5-8f53-a29f318da25c`

**Characters:** 122

```text
The big models were trained for 300,000 steps (3.5 days). ## 5.3 Optimizer

We used the Adam optimizer [17] with β 1 = 0 .
```

### Child 4

**Child ID:** `3d9f5e9f-ceee-4916-bc93-f64ae52dd098`

**Characters:** 13

```text
9 , β 2 = 0 .
```

### Child 5

**Child ID:** `58fb0a67-f9e1-420c-a96c-42f9e43ec6b1`

**Characters:** 327

```text
98 and ϵ = 10 -9 . We varied the learning rate over the course of training, according to the formula:

<!-- formula-not-decoded -->

This corresponds to increasing the learning rate linearly for the first warmup \_ steps training steps, and decreasing it thereafter proportionally to the inverse square root of the step number.
```

### Child 6

**Child ID:** `d95aeab0-55e6-4692-be14-75e489bdeaf2`

**Characters:** 32

```text
We used warmup \_ steps = 4000 .
```

### Child 7

**Child ID:** `1c661e5f-6ed4-43b0-aa77-b2a28c4b73e5`

**Characters:** 79

```text
## 5.4 Regularization

We employ three types of regularization during training:
```

---

# Parent 30

**Parent ID:** `1e64f9a5-9ec1-4c24-b0a5-692c02d5b871`

**Characters:** 587

**Children:** 3

## Parent Content

```text
## 5.4 Regularization

We employ three types of regularization during training:

Residual Dropout We apply dropout [27] to the output of each sub-layer, before it is added to the sub-layer input and normalized. In addition, we apply dropout to the sums of the embeddings and the positional encodings in both the encoder and decoder stacks. For the base model, we use a rate of P drop = 0 . 1 .

Table 2: The Transformer achieves better BLEU scores than previous state-of-the-art models on the English-to-German and English-to-French newstest2014 tests at a fraction of the training cost.
```

## Children

### Child 1

**Child ID:** `21c71b8a-a32e-401f-9f8d-af267dfa8409`

**Characters:** 339

```text
## 5.4 Regularization

We employ three types of regularization during training:

Residual Dropout We apply dropout [27] to the output of each sub-layer, before it is added to the sub-layer input and normalized. In addition, we apply dropout to the sums of the embeddings and the positional encodings in both the encoder and decoder stacks.
```

### Child 2

**Child ID:** `944916a1-d326-4560-92db-adb9ffecda35`

**Characters:** 49

```text
For the base model, we use a rate of P drop = 0 .
```

### Child 3

**Child ID:** `cb5cc8aa-1a04-4b24-9545-fd6522fed60d`

**Characters:** 196

```text
1 . Table 2: The Transformer achieves better BLEU scores than previous state-of-the-art models on the English-to-German and English-to-French newstest2014 tests at a fraction of the training cost.
```

---

# Parent 31

**Parent ID:** `fc1b7b33-59e4-48c1-bbd2-3c3ca85e3c65`

**Characters:** 953

**Children:** 6

## Parent Content

```text
| Model                           | BLEU   | BLEU   | Training Cost (FLOPs)   | Training Cost (FLOPs)   |
|---------------------------------|--------|--------|-------------------------|-------------------------|
|                                 | EN-DE  | EN-FR  | EN-DE                   | EN-FR                   |
| ByteNet [15]                    | 23.75  |        |                         |                         |
| Deep-Att + PosUnk [32]          |        | 39.2   |                         | 1 . 0 · 10 20           |
| GNMT + RL [31]                  | 24.6   | 39.92  | 2 . 3 · 10 19           | 1 . 4 · 10 20           |
| ConvS2S [8]                     | 25.16  | 40.46  | 9 . 6 · 10 18           | 1 . 5 · 10 20           |
| MoE [26]                        | 26.03  | 40.56  | 2 . 0 · 10 19           | 1 . 2 · 10 20           |
| Deep-Att + PosUnk Ensemble [32] |        | 40.4   |                         | 8 . 0 · 10 20           |
```

## Children

### Child 1

**Child ID:** `3d338e4f-d66f-48a0-a759-c9045ca2bbd0`

**Characters:** 587

```text
| Model                           | BLEU   | BLEU   | Training Cost (FLOPs)   | Training Cost (FLOPs)   |
|---------------------------------|--------|--------|-------------------------|-------------------------|
|                                 | EN-DE  | EN-FR  | EN-DE                   | EN-FR                   |
| ByteNet [15]                    | 23.75  |        |                         |                         |
| Deep-Att + PosUnk [32]          |        | 39.2   |                         | 1 . 0 · 10 20           |
| GNMT + RL [31]                  | 24.6   | 39.92  | 2 .
```

### Child 2

**Child ID:** `08fd716c-94dc-418b-a109-fdb366cb32e6`

**Characters:** 25

```text
3 · 10 19           | 1 .
```

### Child 3

**Child ID:** `e3d15f52-50df-498a-b139-f1f3850f854a`

**Characters:** 79

```text
4 · 10 20           |
| ConvS2S [8]                     | 25.16  | 40.46  | 9 .
```

### Child 4

**Child ID:** `dfe461a2-076a-4a12-8615-18fbf8c8fe13`

**Characters:** 25

```text
6 · 10 18           | 1 .
```

### Child 5

**Child ID:** `420195bc-a4f1-4964-a0c9-c959dd91880c`

**Characters:** 79

```text
5 · 10 20           |
| MoE [26]                        | 26.03  | 40.56  | 2 .
```

### Child 6

**Child ID:** `0ac4125a-bd79-4ed1-a494-19e1473c5fe7`

**Characters:** 153

```text
0 · 10 19           | 1 . 2 · 10 20           |
| Deep-Att + PosUnk Ensemble [32] |        | 40.4   |                         | 8 . 0 · 10 20           |
```

---

# Parent 32

**Parent ID:** `4ca5f0c6-dfd9-407a-b3a1-3fb84b1658dd`

**Characters:** 529

**Children:** 6

## Parent Content

```text
| Deep-Att + PosUnk Ensemble [32] |        | 40.4   |                         | 8 . 0 · 10 20           |
| GNMT + RL Ensemble [31]         | 26.30  | 41.16  | 1 . 8 · 10 20           | 1 . 1 · 10 21           |
| ConvS2S Ensemble [8]            | 26.36  | 41.29  | 7 . 7 · 10 19           | 1 . 2 · 10 21           |
| Transformer (base model)        | 27.3   | 38.1   | 3 . 3 · 10 18           | 3 . 3 · 10 18           |
| Transformer (big)               | 28.4   | 41.0   | 2 . 3 · 10 19           | 2 . 3 · 10 19           |
```

## Children

### Child 1

**Child ID:** `1acd2dea-1a9d-43ae-933d-aaabf6278934`

**Characters:** 163

```text
| Deep-Att + PosUnk Ensemble [32] |        | 40.4   |                         | 8 . 0 · 10 20           |
| GNMT + RL Ensemble [31]         | 26.30  | 41.16  | 1 .
```

### Child 2

**Child ID:** `62b914af-01f0-4d29-b238-f29e4e36ebea`

**Characters:** 25

```text
8 · 10 20           | 1 .
```

### Child 3

**Child ID:** `148b07c3-42f2-4261-986b-2df8775521e0`

**Characters:** 79

```text
1 · 10 21           |
| ConvS2S Ensemble [8]            | 26.36  | 41.29  | 7 .
```

### Child 4

**Child ID:** `011c805a-6f26-46ab-9da4-27cc3116ae62`

**Characters:** 25

```text
7 · 10 19           | 1 .
```

### Child 5

**Child ID:** `95d78930-b577-4300-8660-f736ed51245c`

**Characters:** 211

```text
2 · 10 21           |
| Transformer (base model)        | 27.3   | 38.1   | 3 . 3 · 10 18           | 3 . 3 · 10 18           |
| Transformer (big)               | 28.4   | 41.0   | 2 . 3 · 10 19           | 2 .
```

### Child 6

**Child ID:** `aaffc05e-b628-4f1f-8710-4e817ca03838`

**Characters:** 21

```text
3 · 10 19           |
```

---

# Parent 33

**Parent ID:** `62db4bee-75ab-4a25-85db-067b3ae66b3a`

**Characters:** 754

**Children:** 6

## Parent Content

```text
Label Smoothing During training, we employed label smoothing of value ϵ ls = 0 . 1 [30]. This hurts perplexity, as the model learns to be more unsure, but improves accuracy and BLEU score.

## 6 Results

## 6.1 Machine Translation

On the WMT 2014 English-to-German translation task, the big transformer model (Transformer (big) in Table 2) outperforms the best previously reported models (including ensembles) by more than 2 . 0 BLEU, establishing a new state-of-the-art BLEU score of 28 . 4 . The configuration of this model is listed in the bottom line of Table 3. Training took 3 . 5 days on 8 P100 GPUs. Even our base model surpasses all previously published models and ensembles, at a fraction of the training cost of any of the competitive models.
```

## Children

### Child 1

**Child ID:** `15978a33-a88a-4b12-acc1-063850fec299`

**Characters:** 88

```text
Label Smoothing During training, we employed label smoothing of value ϵ ls = 0 . 1 [30].
```

### Child 2

**Child ID:** `5848677e-c89a-4179-9211-be33c4420642`

**Characters:** 400

```text
This hurts perplexity, as the model learns to be more unsure, but improves accuracy and BLEU score. ## 6 Results

## 6.1 Machine Translation

On the WMT 2014 English-to-German translation task, the big transformer model (Transformer (big) in Table 2) outperforms the best previously reported models (including ensembles) by more than 2 . 0 BLEU, establishing a new state-of-the-art BLEU score of 28 .
```

### Child 3

**Child ID:** `73c659a0-9707-4bd6-b488-1fb790d5958c`

**Characters:** 3

```text
4 .
```

### Child 4

**Child ID:** `504ec086-273b-4b3a-a775-acefefdd5b9e`

**Characters:** 72

```text
The configuration of this model is listed in the bottom line of Table 3.
```

### Child 5

**Child ID:** `8fbb2d74-8cfa-487d-8867-498e9371739c`

**Characters:** 17

```text
Training took 3 .
```

### Child 6

**Child ID:** `03d88baa-3f27-408a-8aeb-71aab217f161`

**Characters:** 168

```text
5 days on 8 P100 GPUs. Even our base model surpasses all previously published models and ensembles, at a fraction of the training cost of any of the competitive models.
```

---

# Parent 34

**Parent ID:** `73dea70d-6567-44fd-9ed6-7fe933bffece`

**Characters:** 810

**Children:** 7

## Parent Content

```text
On the WMT 2014 English-to-French translation task, our big model achieves a BLEU score of 41 . 0 , outperforming all of the previously published single models, at less than 1 / 4 the training cost of the previous state-of-the-art model. The Transformer (big) model trained for English-to-French used dropout rate P drop = 0 . 1 , instead of 0 . 3 .

For the base models, we used a single model obtained by averaging the last 5 checkpoints, which were written at 10-minute intervals. For the big models, we averaged the last 20 checkpoints. We used beam search with a beam size of 4 and length penalty α = 0 . 6 [31]. These hyperparameters were chosen after experimentation on the development set. We set the maximum output length during inference to input length + 50 , but terminate early when possible [31].
```

## Children

### Child 1

**Child ID:** `0fd4bfe1-6bbe-460b-9383-e72f7f0cd1f1`

**Characters:** 237

```text
On the WMT 2014 English-to-French translation task, our big model achieves a BLEU score of 41 . 0 , outperforming all of the previously published single models, at less than 1 / 4 the training cost of the previous state-of-the-art model.
```

### Child 2

**Child ID:** `bc75dd41-2126-4b83-95ef-47fe082fb681`

**Characters:** 88

```text
The Transformer (big) model trained for English-to-French used dropout rate P drop = 0 .
```

### Child 3

**Child ID:** `2a074893-92d7-4d7e-8222-66e0b6126072`

**Characters:** 18

```text
1 , instead of 0 .
```

### Child 4

**Child ID:** `6420638c-4046-4f87-b5b4-e3d1b8331df3`

**Characters:** 136

```text
3 . For the base models, we used a single model obtained by averaging the last 5 checkpoints, which were written at 10-minute intervals.
```

### Child 5

**Child ID:** `49bb3781-19b9-45a9-95f8-852dfaf3b1ef`

**Characters:** 125

```text
For the big models, we averaged the last 20 checkpoints. We used beam search with a beam size of 4 and length penalty α = 0 .
```

### Child 6

**Child ID:** `bdd5d863-2e8c-494c-a9ea-cd636037ec1b`

**Characters:** 7

```text
6 [31].
```

### Child 7

**Child ID:** `bc23ad7f-a69c-482b-b27c-7f79b82964bb`

**Characters:** 192

```text
These hyperparameters were chosen after experimentation on the development set. We set the maximum output length during inference to input length + 50 , but terminate early when possible [31].
```

---

# Parent 35

**Parent ID:** `583ca640-22d1-48d6-a636-ddc3f4510afd`

**Characters:** 731

**Children:** 3

## Parent Content

```text
Table 2 summarizes our results and compares our translation quality and training costs to other model architectures from the literature. We estimate the number of floating point operations used to train a model by multiplying the training time, the number of GPUs used, and an estimate of the sustained single-precision floating-point capacity of each GPU 5 .

## 6.2 Model Variations

To evaluate the importance of different components of the Transformer, we varied our base model in different ways, measuring the change in performance on English-to-German translation on the development set, newstest2013. We used beam search as described in the previous section, but no checkpoint averaging. We present these results in Table 3.
```

## Children

### Child 1

**Child ID:** `e39f46f6-c683-421e-8269-4a64adf25c53`

**Characters:** 606

```text
Table 2 summarizes our results and compares our translation quality and training costs to other model architectures from the literature. We estimate the number of floating point operations used to train a model by multiplying the training time, the number of GPUs used, and an estimate of the sustained single-precision floating-point capacity of each GPU 5 . ## 6.2 Model Variations

To evaluate the importance of different components of the Transformer, we varied our base model in different ways, measuring the change in performance on English-to-German translation on the development set, newstest2013.
```

### Child 2

**Child ID:** `75aadd0e-81f3-4ea2-a29d-35ebc72b4314`

**Characters:** 86

```text
We used beam search as described in the previous section, but no checkpoint averaging.
```

### Child 3

**Child ID:** `1f9dedee-ee66-4f93-aaac-978e2e26fe65`

**Characters:** 36

```text
We present these results in Table 3.
```

---

# Parent 36

**Parent ID:** `042a5a0b-df55-4d88-88db-ba3497f1ab44`

**Characters:** 707

**Children:** 4

## Parent Content

```text
In Table 3 rows (A), we vary the number of attention heads and the attention key and value dimensions, keeping the amount of computation constant, as described in Section 3.2.2. While single-head attention is 0.9 BLEU worse than the best setting, quality also drops off with too many heads.

5 We used values of 2.8, 3.7, 6.0 and 9.5 TFLOPS for K80, K40, M40 and P100, respectively.

Table 3: Variations on the Transformer architecture. Unlisted values are identical to those of the base model. All metrics are on the English-to-German translation development set, newstest2013. Listed perplexities are per-wordpiece, according to our byte-pair encoding, and should not be compared to per-word perplexities.
```

## Children

### Child 1

**Child ID:** `aee7af0c-a2fc-42af-b400-9438e1a07a6d`

**Characters:** 381

```text
In Table 3 rows (A), we vary the number of attention heads and the attention key and value dimensions, keeping the amount of computation constant, as described in Section 3.2.2. While single-head attention is 0.9 BLEU worse than the best setting, quality also drops off with too many heads. 5 We used values of 2.8, 3.7, 6.0 and 9.5 TFLOPS for K80, K40, M40 and P100, respectively.
```

### Child 2

**Child ID:** `8a991749-51c6-41d3-8c1c-aa150f6e0f0c`

**Characters:** 52

```text
Table 3: Variations on the Transformer architecture.
```

### Child 3

**Child ID:** `9fd19269-7ee5-4041-b77b-e6925f11e58f`

**Characters:** 57

```text
Unlisted values are identical to those of the base model.
```

### Child 4

**Child ID:** `2c35e1c6-42fa-48c4-a42b-7f26291a1c58`

**Characters:** 212

```text
All metrics are on the English-to-German translation development set, newstest2013. Listed perplexities are per-wordpiece, according to our byte-pair encoding, and should not be compared to per-word perplexities.
```

---

# Parent 37

**Parent ID:** `7720300f-fac9-4de3-89cc-02468bad96a0`

**Characters:** 847

**Children:** 1

## Parent Content

```text
|      | N                                         | d model                                   | d ff                                      | h                                         | d k                                       | d v                                       | P drop                                    | ϵ ls                                      | train steps   |   PPL (dev) |   BLEU (dev) |   params × 10 6 |
|------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|---------------|-------------|--------------|-----------------|
```

## Children

### Child 1

**Child ID:** `3f10cec6-aeb2-4043-a81b-e583911dc990`

**Characters:** 847

```text
|      | N                                         | d model                                   | d ff                                      | h                                         | d k                                       | d v                                       | P drop                                    | ϵ ls                                      | train steps   |   PPL (dev) |   BLEU (dev) |   params × 10 6 |
|------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|---------------|-------------|--------------|-----------------|
```

---

# Parent 38

**Parent ID:** `578f6f75-54ab-4739-b1cc-6c9a354bbe9d`

**Characters:** 847

**Children:** 1

## Parent Content

```text
| base | 6                                         | 512                                       | 2048                                      | 8                                         | 64                                        | 64                                        | 0.1                                       | 0.1                                       | 100K          |        4.92 |         25.8 |              65 |
|      |                                           |                                           |                                           | 1                                         | 512                                       | 512                                       |                                           |                                           |               |        5.29 |         24.9 |                 |
```

## Children

### Child 1

**Child ID:** `ac1e7fcc-d93d-4e78-b513-9550de0f9eae`

**Characters:** 847

```text
| base | 6                                         | 512                                       | 2048                                      | 8                                         | 64                                        | 64                                        | 0.1                                       | 0.1                                       | 100K          |        4.92 |         25.8 |              65 |
|      |                                           |                                           |                                           | 1                                         | 512                                       | 512                                       |                                           |                                           |               |        5.29 |         24.9 |                 |
```

---

# Parent 39

**Parent ID:** `4060526b-9fe0-4423-8eec-79cacbca55ad`

**Characters:** 847

**Children:** 1

## Parent Content

```text
|      |                                           |                                           |                                           | 4                                         | 128                                       | 128                                       |                                           |                                           |               |        5.00 |         25.5 |                 |
| (A)  |                                           |                                           |                                           | 16                                        | 32                                        | 32                                        |                                           |                                           |               |        4.91 |         25.8 |                 |
```

## Children

### Child 1

**Child ID:** `4e98c80e-c321-4c84-a89a-bcc67520fb92`

**Characters:** 847

```text
|      |                                           |                                           |                                           | 4                                         | 128                                       | 128                                       |                                           |                                           |               |        5.00 |         25.5 |                 |
| (A)  |                                           |                                           |                                           | 16                                        | 32                                        | 32                                        |                                           |                                           |               |        4.91 |         25.8 |                 |
```

---

# Parent 40

**Parent ID:** `815b2902-7ef7-4b8d-924a-9a2fb60b5b23`

**Characters:** 847

**Children:** 1

## Parent Content

```text
|      |                                           |                                           |                                           | 32                                        | 16                                        | 16                                        |                                           |                                           |               |        5.01 |         25.4 |                 |
|      |                                           |                                           |                                           |                                           | 16                                        |                                           |                                           |                                           |               |        5.16 |         25.1 |              58 |
```

## Children

### Child 1

**Child ID:** `2be43f44-9afc-4cf3-b9c5-d97a19a9f56f`

**Characters:** 847

```text
|      |                                           |                                           |                                           | 32                                        | 16                                        | 16                                        |                                           |                                           |               |        5.01 |         25.4 |                 |
|      |                                           |                                           |                                           |                                           | 16                                        |                                           |                                           |                                           |               |        5.16 |         25.1 |              58 |
```

---

# Parent 41

**Parent ID:** `b6525e74-7bb7-4b8e-a24b-f804e5eb1cfb`

**Characters:** 847

**Children:** 1

## Parent Content

```text
| (B)  |                                           |                                           |                                           |                                           | 32                                        |                                           |                                           |                                           |               |        5.01 |         25.4 |              60 |
|      | 2                                         |                                           |                                           |                                           |                                           |                                           |                                           |                                           |               |        6.11 |         23.7 |              36 |
```

## Children

### Child 1

**Child ID:** `42c4f57e-a8bb-4927-941a-3a5d1ff38fed`

**Characters:** 847

```text
| (B)  |                                           |                                           |                                           |                                           | 32                                        |                                           |                                           |                                           |               |        5.01 |         25.4 |              60 |
|      | 2                                         |                                           |                                           |                                           |                                           |                                           |                                           |                                           |               |        6.11 |         23.7 |              36 |
```

---

# Parent 42

**Parent ID:** `80d1d79c-0227-475b-b7d3-6f40305c7c45`

**Characters:** 847

**Children:** 1

## Parent Content

```text
|      | 4                                         |                                           |                                           |                                           |                                           |                                           |                                           |                                           |               |        5.19 |         25.3 |              50 |
|      | 8                                         |                                           |                                           |                                           |                                           |                                           |                                           |                                           |               |        4.88 |         25.5 |              80 |
```

## Children

### Child 1

**Child ID:** `d1eac074-64cc-453d-9ff4-779fcf5ee404`

**Characters:** 847

```text
|      | 4                                         |                                           |                                           |                                           |                                           |                                           |                                           |                                           |               |        5.19 |         25.3 |              50 |
|      | 8                                         |                                           |                                           |                                           |                                           |                                           |                                           |                                           |               |        4.88 |         25.5 |              80 |
```

---

# Parent 43

**Parent ID:** `800a2478-bfbe-40b8-a869-643ee14038f4`

**Characters:** 847

**Children:** 1

## Parent Content

```text
| (C)  |                                           | 256                                       |                                           |                                           | 32                                        | 32                                        |                                           |                                           |               |        5.75 |         24.5 |              28 |
|      |                                           | 1024                                      |                                           |                                           | 128                                       | 128                                       |                                           |                                           |               |        4.66 |         26.0 |             168 |
```

## Children

### Child 1

**Child ID:** `ce62918f-e1cb-4ae1-a69b-4bca1549f1d5`

**Characters:** 847

```text
| (C)  |                                           | 256                                       |                                           |                                           | 32                                        | 32                                        |                                           |                                           |               |        5.75 |         24.5 |              28 |
|      |                                           | 1024                                      |                                           |                                           | 128                                       | 128                                       |                                           |                                           |               |        4.66 |         26.0 |             168 |
```

---

# Parent 44

**Parent ID:** `6b6691c6-e7fb-4d8f-b994-52b1ad0d60e1`

**Characters:** 847

**Children:** 1

## Parent Content

```text
|      |                                           |                                           | 1024                                      |                                           |                                           |                                           |                                           |                                           |               |        5.12 |         25.4 |              53 |
|      |                                           |                                           | 4096                                      |                                           |                                           |                                           |                                           |                                           |               |        4.75 |         26.2 |              90 |
```

## Children

### Child 1

**Child ID:** `953c2af7-2832-4421-8df6-414c53919b5e`

**Characters:** 847

```text
|      |                                           |                                           | 1024                                      |                                           |                                           |                                           |                                           |                                           |               |        5.12 |         25.4 |              53 |
|      |                                           |                                           | 4096                                      |                                           |                                           |                                           |                                           |                                           |               |        4.75 |         26.2 |              90 |
```

---

# Parent 45

**Parent ID:** `4a87f047-9507-4bab-800c-01de7b50f41b`

**Characters:** 847

**Children:** 1

## Parent Content

```text
|      |                                           |                                           |                                           |                                           |                                           |                                           | 0.0                                       |                                           |               |        5.77 |         24.6 |                 |
|      |                                           |                                           |                                           |                                           |                                           |                                           | 0.2                                       |                                           |               |        4.95 |         25.5 |                 |
```

## Children

### Child 1

**Child ID:** `d461b077-81f9-4947-b066-7a18cd04e2fb`

**Characters:** 847

```text
|      |                                           |                                           |                                           |                                           |                                           |                                           | 0.0                                       |                                           |               |        5.77 |         24.6 |                 |
|      |                                           |                                           |                                           |                                           |                                           |                                           | 0.2                                       |                                           |               |        4.95 |         25.5 |                 |
```

---

# Parent 46

**Parent ID:** `b99ec123-ad67-4891-a6b8-57d13544adb1`

**Characters:** 847

**Children:** 1

## Parent Content

```text
| (D)  |                                           |                                           |                                           |                                           |                                           |                                           |                                           | 0.0                                       |               |        4.67 |         25.3 |                 |
|      |                                           |                                           |                                           |                                           |                                           |                                           |                                           | 0.2                                       |               |        5.47 |         25.7 |                 |
```

## Children

### Child 1

**Child ID:** `9e50737b-0f24-45d0-8c86-5e7fc8ebfdc2`

**Characters:** 847

```text
| (D)  |                                           |                                           |                                           |                                           |                                           |                                           |                                           | 0.0                                       |               |        4.67 |         25.3 |                 |
|      |                                           |                                           |                                           |                                           |                                           |                                           |                                           | 0.2                                       |               |        5.47 |         25.7 |                 |
```

---

# Parent 47

**Parent ID:** `6b737b23-7073-45aa-b4b3-fff22076e704`

**Characters:** 847

**Children:** 1

## Parent Content

```text
| (E)  | positional embedding instead of sinusoids | positional embedding instead of sinusoids | positional embedding instead of sinusoids | positional embedding instead of sinusoids | positional embedding instead of sinusoids | positional embedding instead of sinusoids | positional embedding instead of sinusoids | positional embedding instead of sinusoids |               |        4.92 |         25.7 |                 |
| big  | 6                                         | 1024                                      | 4096                                      | 16                                        |                                           |                                           | 0.3                                       |                                           | 300K          |        4.33 |         26.4 |             213 |
```

## Children

### Child 1

**Child ID:** `dcddb65b-9c2b-4c2e-8d2c-1823576b36f7`

**Characters:** 847

```text
| (E)  | positional embedding instead of sinusoids | positional embedding instead of sinusoids | positional embedding instead of sinusoids | positional embedding instead of sinusoids | positional embedding instead of sinusoids | positional embedding instead of sinusoids | positional embedding instead of sinusoids | positional embedding instead of sinusoids |               |        4.92 |         25.7 |                 |
| big  | 6                                         | 1024                                      | 4096                                      | 16                                        |                                           |                                           | 0.3                                       |                                           | 300K          |        4.33 |         26.4 |             213 |
```

---

# Parent 48

**Parent ID:** `b9071a29-99ff-471f-b830-25122ecdd1cd`

**Characters:** 776

**Children:** 3

## Parent Content

```text
In Table 3 rows (B), we observe that reducing the attention key size d k hurts model quality. This suggests that determining compatibility is not easy and that a more sophisticated compatibility function than dot product may be beneficial. We further observe in rows (C) and (D) that, as expected, bigger models are better, and dropout is very helpful in avoiding over-fitting. In row (E) we replace our sinusoidal positional encoding with learned positional embeddings [8], and observe nearly identical results to the base model.

## 7 Conclusion

In this work, we presented the Transformer, the first sequence transduction model based entirely on attention, replacing the recurrent layers most commonly used in encoder-decoder architectures with multi-headed self-attention.
```

## Children

### Child 1

**Child ID:** `c80a1bae-ddb5-4ff1-9536-00f6afb8e1f2`

**Characters:** 239

```text
In Table 3 rows (B), we observe that reducing the attention key size d k hurts model quality. This suggests that determining compatibility is not easy and that a more sophisticated compatibility function than dot product may be beneficial.
```

### Child 2

**Child ID:** `e2223974-966d-4064-b519-bab518e586e1`

**Characters:** 137

```text
We further observe in rows (C) and (D) that, as expected, bigger models are better, and dropout is very helpful in avoiding over-fitting.
```

### Child 3

**Child ID:** `7e80774a-4b89-4907-91af-d24da643eca7`

**Characters:** 397

```text
In row (E) we replace our sinusoidal positional encoding with learned positional embeddings [8], and observe nearly identical results to the base model. ## 7 Conclusion

In this work, we presented the Transformer, the first sequence transduction model based entirely on attention, replacing the recurrent layers most commonly used in encoder-decoder architectures with multi-headed self-attention.
```

---

# Parent 49

**Parent ID:** `e8deb702-f22c-4f25-87d7-8d2df87e6931`

**Characters:** 992

**Children:** 5

## Parent Content

```text
For translation tasks, the Transformer can be trained significantly faster than architectures based on recurrent or convolutional layers. On both WMT 2014 English-to-German and WMT 2014 English-to-French translation tasks, we achieve a new state of the art. In the former task our best model outperforms even all previously reported ensembles.

We are excited about the future of attention-based models and plan to apply them to other tasks. We plan to extend the Transformer to problems involving input and output modalities other than text and to investigate local, restricted attention mechanisms to efficiently handle large inputs and outputs such as images, audio and video. Making generation less sequential is another research goals of ours.

The code we used to train and evaluate our models is available at https://github.com/ tensorflow/tensor2tensor .

Acknowledgements We are grateful to Nal Kalchbrenner and Stephan Gouws for their fruitful comments, corrections and inspiration.
```

## Children

### Child 1

**Child ID:** `571baae4-ea15-4a34-9024-adaaeff1cbe0`

**Characters:** 257

```text
For translation tasks, the Transformer can be trained significantly faster than architectures based on recurrent or convolutional layers. On both WMT 2014 English-to-German and WMT 2014 English-to-French translation tasks, we achieve a new state of the art.
```

### Child 2

**Child ID:** `ed27ecaa-0f0c-47a3-bb8f-c370f4603a40`

**Characters:** 85

```text
In the former task our best model outperforms even all previously reported ensembles.
```

### Child 3

**Child ID:** `e853764c-8000-4017-96fc-1befd9f24b95`

**Characters:** 403

```text
We are excited about the future of attention-based models and plan to apply them to other tasks. We plan to extend the Transformer to problems involving input and output modalities other than text and to investigate local, restricted attention mechanisms to efficiently handle large inputs and outputs such as images, audio and video. Making generation less sequential is another research goals of ours.
```

### Child 4

**Child ID:** `a5b48a87-6c6f-4582-92b3-88ab8590f5c9`

**Characters:** 112

```text
The code we used to train and evaluate our models is available at https://github.com/ tensorflow/tensor2tensor .
```

### Child 5

**Child ID:** `a779f4b5-589b-460e-81a2-cb864b567b2a`

**Characters:** 128

```text
Acknowledgements We are grateful to Nal Kalchbrenner and Stephan Gouws for their fruitful comments, corrections and inspiration.
```

---

# Parent 50

**Parent ID:** `f975d335-5e6e-4fd0-82d9-b7ca9910651e`

**Characters:** 143

**Children:** 1

## Parent Content

```text
Acknowledgements We are grateful to Nal Kalchbrenner and Stephan Gouws for their fruitful comments, corrections and inspiration.

## References
```

## Children

### Child 1

**Child ID:** `67a92ba8-f2f1-46b7-8656-7e018e7c4c82`

**Characters:** 142

```text
Acknowledgements We are grateful to Nal Kalchbrenner and Stephan Gouws for their fruitful comments, corrections and inspiration. ## References
```

---

# Parent 51

**Parent ID:** `e50b1110-203f-44e5-88ed-312306b89663`

**Characters:** 943

**Children:** 12

## Parent Content

```text
- [1] Jimmy Lei Ba, Jamie Ryan Kiros, and Geoffrey E Hinton. Layer normalization. arXiv preprint arXiv:1607.06450 , 2016.
- [2] Dzmitry Bahdanau, Kyunghyun Cho, and Yoshua Bengio. Neural machine translation by jointly learning to align and translate. CoRR , abs/1409.0473, 2014.
- [3] Denny Britz, Anna Goldie, Minh-Thang Luong, and Quoc V. Le. Massive exploration of neural machine translation architectures. CoRR , abs/1703.03906, 2017.
- [4] Jianpeng Cheng, Li Dong, and Mirella Lapata. Long short-term memory-networks for machine reading. arXiv preprint arXiv:1601.06733 , 2016.
- [5] Kyunghyun Cho, Bart van Merrienboer, Caglar Gulcehre, Fethi Bougares, Holger Schwenk, and Yoshua Bengio. Learning phrase representations using rnn encoder-decoder for statistical machine translation. CoRR , abs/1406.1078, 2014.
- [6] Francois Chollet. Xception: Deep learning with depthwise separable convolutions. arXiv preprint arXiv:1610.02357 , 2016.
```

## Children

### Child 1

**Child ID:** `06427e71-9008-4169-a02e-fbdc44c23930`

**Characters:** 81

```text
- [1] Jimmy Lei Ba, Jamie Ryan Kiros, and Geoffrey E Hinton. Layer normalization.
```

### Child 2

**Child ID:** `455552e1-18b4-4c90-a076-4e6d73f1493d`

**Characters:** 39

```text
arXiv preprint arXiv:1607.06450 , 2016.
```

### Child 3

**Child ID:** `4a96ffc3-4f11-4202-816b-e361b0061107`

**Characters:** 128

```text
- [2] Dzmitry Bahdanau, Kyunghyun Cho, and Yoshua Bengio. Neural machine translation by jointly learning to align and translate.
```

### Child 4

**Child ID:** `97bda068-2c22-4b0c-818c-8926990c1505`

**Characters:** 27

```text
CoRR , abs/1409.0473, 2014.
```

### Child 5

**Child ID:** `aea64f3e-8790-478d-90c5-39c083d7525b`

**Characters:** 61

```text
- [3] Denny Britz, Anna Goldie, Minh-Thang Luong, and Quoc V.
```

### Child 6

**Child ID:** `26420549-fa92-4e92-83ae-13e19e75c057`

**Characters:** 3

```text
Le.
```

### Child 7

**Child ID:** `3f2de2f2-47ec-4516-b9a8-732840a60ae6`

**Characters:** 64

```text
Massive exploration of neural machine translation architectures.
```

### Child 8

**Child ID:** `a08d74d9-5a00-472a-a058-c247dbd742c5`

**Characters:** 28

```text
CoRR , abs/1703.03906, 2017.
```

### Child 9

**Child ID:** `6a46b399-f010-4be7-8820-101358cea29f`

**Characters:** 103

```text
- [4] Jianpeng Cheng, Li Dong, and Mirella Lapata. Long short-term memory-networks for machine reading.
```

### Child 10

**Child ID:** `555887bc-f609-410c-b1f9-63655eb12d46`

**Characters:** 39

```text
arXiv preprint arXiv:1601.06733 , 2016.
```

### Child 11

**Child ID:** `653591b0-5e18-4814-bdd9-838adde4898b`

**Characters:** 233

```text
- [5] Kyunghyun Cho, Bart van Merrienboer, Caglar Gulcehre, Fethi Bougares, Holger Schwenk, and Yoshua Bengio. Learning phrase representations using rnn encoder-decoder for statistical machine translation. CoRR , abs/1406.1078, 2014.
```

### Child 12

**Child ID:** `6646568d-4100-44c4-a23c-e69a273843d2`

**Characters:** 126

```text
- [6] Francois Chollet. Xception: Deep learning with depthwise separable convolutions. arXiv preprint arXiv:1610.02357 , 2016.
```

---

# Parent 52

**Parent ID:** `725888a9-6ffe-49aa-b0c2-df01bfa055f9`

**Characters:** 970

**Children:** 11

## Parent Content

```text
- [6] Francois Chollet. Xception: Deep learning with depthwise separable convolutions. arXiv preprint arXiv:1610.02357 , 2016.
- [7] Junyoung Chung, Çaglar Gülçehre, Kyunghyun Cho, and Yoshua Bengio. Empirical evaluation of gated recurrent neural networks on sequence modeling. CoRR , abs/1412.3555, 2014.
- [8] Jonas Gehring, Michael Auli, David Grangier, Denis Yarats, and Yann N. Dauphin. Convolutional sequence to sequence learning. arXiv preprint arXiv:1705.03122v2 , 2017.
- [9] Alex Graves. Generating sequences with recurrent neural networks. arXiv preprint arXiv:1308.0850 , 2013.
- [10] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition. In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition , pages 770-778, 2016.
- [11] Sepp Hochreiter, Yoshua Bengio, Paolo Frasconi, and Jürgen Schmidhuber. Gradient flow in recurrent nets: the difficulty of learning long-term dependencies, 2001.
```

## Children

### Child 1

**Child ID:** `33a2dcef-95fa-4d9a-a276-75c915eadea5`

**Characters:** 86

```text
- [6] Francois Chollet. Xception: Deep learning with depthwise separable convolutions.
```

### Child 2

**Child ID:** `97294093-e6b4-4f27-9608-f1b327c6901c`

**Characters:** 39

```text
arXiv preprint arXiv:1610.02357 , 2016.
```

### Child 3

**Child ID:** `2d43de26-a839-40cd-87f8-9921f07a041e`

**Characters:** 178

```text
- [7] Junyoung Chung, Çaglar Gülçehre, Kyunghyun Cho, and Yoshua Bengio. Empirical evaluation of gated recurrent neural networks on sequence modeling. CoRR , abs/1412.3555, 2014.
```

### Child 4

**Child ID:** `1d2bbaff-9e3c-40c9-8377-666bb9336d33`

**Characters:** 76

```text
- [8] Jonas Gehring, Michael Auli, David Grangier, Denis Yarats, and Yann N.
```

### Child 5

**Child ID:** `62272572-1e71-4188-b212-0dcb43e1ece8`

**Characters:** 8

```text
Dauphin.
```

### Child 6

**Child ID:** `ef17903e-6c7e-4fcd-9470-0fc03c1abc80`

**Characters:** 86

```text
Convolutional sequence to sequence learning. arXiv preprint arXiv:1705.03122v2 , 2017.
```

### Child 7

**Child ID:** `de5353c3-b8ff-4b13-ac97-a484f3d2b40e`

**Characters:** 71

```text
- [9] Alex Graves. Generating sequences with recurrent neural networks.
```

### Child 8

**Child ID:** `0f2b492b-56e4-45dc-a31e-16c048dba4b0`

**Characters:** 38

```text
arXiv preprint arXiv:1308.0850 , 2013.
```

### Child 9

**Child ID:** `31761e7b-c6a7-4a53-865c-d7b1675b1347`

**Characters:** 107

```text
- [10] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition.
```

### Child 10

**Child ID:** `49acf487-bf6b-48c5-8421-09b9fb3337bc`

**Characters:** 103

```text
In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition , pages 770-778, 2016.
```

### Child 11

**Child ID:** `fababa7f-7598-40a2-b250-27b32ef3fdbf`

**Characters:** 168

```text
- [11] Sepp Hochreiter, Yoshua Bengio, Paolo Frasconi, and Jürgen Schmidhuber. Gradient flow in recurrent nets: the difficulty of learning long-term dependencies, 2001.
```

---

# Parent 53

**Parent ID:** `b9fde98c-8683-4d61-8591-0c193f5c558b`

**Characters:** 879

**Children:** 12

## Parent Content

```text
- [12] Sepp Hochreiter and Jürgen Schmidhuber. Long short-term memory. Neural computation , 9(8):1735-1780, 1997.
- [13] Rafal Jozefowicz, Oriol Vinyals, Mike Schuster, Noam Shazeer, and Yonghui Wu. Exploring the limits of language modeling. arXiv preprint arXiv:1602.02410 , 2016.
- [14] Łukasz Kaiser and Ilya Sutskever. Neural GPUs learn algorithms. In International Conference on Learning Representations (ICLR) , 2016.
- [15] Nal Kalchbrenner, Lasse Espeholt, Karen Simonyan, Aaron van den Oord, Alex Graves, and Koray Kavukcuoglu. Neural machine translation in linear time. arXiv preprint arXiv:1610.10099v2 , 2017.
- [16] Yoon Kim, Carl Denton, Luong Hoang, and Alexander M. Rush. Structured attention networks. In International Conference on Learning Representations , 2017.
- [17] Diederik Kingma and Jimmy Ba. Adam: A method for stochastic optimization. In ICLR , 2015.
```

## Children

### Child 1

**Child ID:** `15ed7ed3-6042-4d27-9d42-0ac20e95a1e5`

**Characters:** 46

```text
- [12] Sepp Hochreiter and Jürgen Schmidhuber.
```

### Child 2

**Child ID:** `c6a4bc0d-90b8-413d-812e-4a53986a56fb`

**Characters:** 23

```text
Long short-term memory.
```

### Child 3

**Child ID:** `1c41b814-57f7-44e1-9fc5-4a9f69c7e10a`

**Characters:** 170

```text
Neural computation , 9(8):1735-1780, 1997. - [13] Rafal Jozefowicz, Oriol Vinyals, Mike Schuster, Noam Shazeer, and Yonghui Wu. Exploring the limits of language modeling.
```

### Child 4

**Child ID:** `183b38ed-ad0d-4c6b-8ed6-62222694a0a2`

**Characters:** 39

```text
arXiv preprint arXiv:1602.02410 , 2016.
```

### Child 5

**Child ID:** `acd50111-2176-49b9-b6f6-12d25ac94b4f`

**Characters:** 141

```text
- [14] Łukasz Kaiser and Ilya Sutskever. Neural GPUs learn algorithms. In International Conference on Learning Representations (ICLR) , 2016.
```

### Child 6

**Child ID:** `3c11c676-d2c1-4950-87ee-db25c079fff8`

**Characters:** 155

```text
- [15] Nal Kalchbrenner, Lasse Espeholt, Karen Simonyan, Aaron van den Oord, Alex Graves, and Koray Kavukcuoglu. Neural machine translation in linear time.
```

### Child 7

**Child ID:** `7a94bd78-123e-4150-85fc-165e1ece8743`

**Characters:** 41

```text
arXiv preprint arXiv:1610.10099v2 , 2017.
```

### Child 8

**Child ID:** `21c3d103-8a0d-445e-8a49-b436e4fe4c12`

**Characters:** 59

```text
- [16] Yoon Kim, Carl Denton, Luong Hoang, and Alexander M.
```

### Child 9

**Child ID:** `24036109-1127-45d5-b98e-aa825d3a34ab`

**Characters:** 5

```text
Rush.
```

### Child 10

**Child ID:** `a100adca-93c3-4ccb-917f-7a7267de8b2b`

**Characters:** 30

```text
Structured attention networks.
```

### Child 11

**Child ID:** `36fdd3cf-a68b-4c99-af0f-7aa04fda3c7f`

**Characters:** 63

```text
In International Conference on Learning Representations , 2017.
```

### Child 12

**Child ID:** `a0dd39bb-cb99-49b4-be32-13d3194b2739`

**Characters:** 96

```text
- [17] Diederik Kingma and Jimmy Ba. Adam: A method for stochastic optimization. In ICLR , 2015.
```

---

# Parent 54

**Parent ID:** `18c2fc6f-f82d-492c-b0a4-887c191f96f0`

**Characters:** 559

**Children:** 7

## Parent Content

```text
- [17] Diederik Kingma and Jimmy Ba. Adam: A method for stochastic optimization. In ICLR , 2015.
- [18] Oleksii Kuchaiev and Boris Ginsburg. Factorization tricks for LSTM networks. arXiv preprint arXiv:1703.10722 , 2017.
- [19] Zhouhan Lin, Minwei Feng, Cicero Nogueira dos Santos, Mo Yu, Bing Xiang, Bowen Zhou, and Yoshua Bengio. A structured self-attentive sentence embedding. arXiv preprint arXiv:1703.03130 , 2017.
- [20] Samy Bengio Łukasz Kaiser. Can active memory replace attention? In Advances in Neural Information Processing Systems, (NIPS) , 2016.
```

## Children

### Child 1

**Child ID:** `3b7eb2a4-bcb6-4937-ad11-2f4720092377`

**Characters:** 80

```text
- [17] Diederik Kingma and Jimmy Ba. Adam: A method for stochastic optimization.
```

### Child 2

**Child ID:** `8e89c385-d278-451e-ba1e-37eb5441c1bd`

**Characters:** 15

```text
In ICLR , 2015.
```

### Child 3

**Child ID:** `fc519f60-ef5e-464c-83f8-03def4fa0d43`

**Characters:** 83

```text
- [18] Oleksii Kuchaiev and Boris Ginsburg. Factorization tricks for LSTM networks.
```

### Child 4

**Child ID:** `cb3dcd54-4a9a-4bd9-a5a5-afeb4a95a4ae`

**Characters:** 39

```text
arXiv preprint arXiv:1703.10722 , 2017.
```

### Child 5

**Child ID:** `227873d3-b994-4945-ac37-55c44f728483`

**Characters:** 158

```text
- [19] Zhouhan Lin, Minwei Feng, Cicero Nogueira dos Santos, Mo Yu, Bing Xiang, Bowen Zhou, and Yoshua Bengio. A structured self-attentive sentence embedding.
```

### Child 6

**Child ID:** `95920eb2-57f0-46b1-b25e-0a2ccbb1ab88`

**Characters:** 39

```text
arXiv preprint arXiv:1703.03130 , 2017.
```

### Child 7

**Child ID:** `d80112ec-98ff-4b8c-847a-cf4cba5ddca0`

**Characters:** 139

```text
- [20] Samy Bengio Łukasz Kaiser. Can active memory replace attention? In Advances in Neural Information Processing Systems, (NIPS) , 2016.
```

---

# Parent 55

**Parent ID:** `2aed8cb7-855c-4e6a-b61b-ec5f4eb10b1c`

**Characters:** 772

**Children:** 9

## Parent Content

```text
- [21] Minh-Thang Luong, Hieu Pham, and Christopher D Manning. Effective approaches to attentionbased neural machine translation. arXiv preprint arXiv:1508.04025 , 2015.
- [22] Ankur Parikh, Oscar Täckström, Dipanjan Das, and Jakob Uszkoreit. A decomposable attention model. In Empirical Methods in Natural Language Processing , 2016.
- [23] Romain Paulus, Caiming Xiong, and Richard Socher. A deep reinforced model for abstractive summarization. arXiv preprint arXiv:1705.04304 , 2017.
- [24] Ofir Press and Lior Wolf. Using the output embedding to improve language models. arXiv preprint arXiv:1608.05859 , 2016.
- [25] Rico Sennrich, Barry Haddow, and Alexandra Birch. Neural machine translation of rare words with subword units. arXiv preprint arXiv:1508.07909 , 2015.
```

## Children

### Child 1

**Child ID:** `6a0c95c0-1da6-4de6-88e2-64ea8f9ae2a2`

**Characters:** 129

```text
- [21] Minh-Thang Luong, Hieu Pham, and Christopher D Manning. Effective approaches to attentionbased neural machine translation.
```

### Child 2

**Child ID:** `e0835ef4-47f2-4fd2-aafd-e1fe76346b31`

**Characters:** 39

```text
arXiv preprint arXiv:1508.04025 , 2015.
```

### Child 3

**Child ID:** `080255a4-7787-4aa5-bf9c-b48ab6676192`

**Characters:** 104

```text
- [22] Ankur Parikh, Oscar Täckström, Dipanjan Das, and Jakob Uszkoreit. A decomposable attention model.
```

### Child 4

**Child ID:** `957e5be2-e5dc-4c39-95fd-f7fc1d3d648f`

**Characters:** 59

```text
In Empirical Methods in Natural Language Processing , 2016.
```

### Child 5

**Child ID:** `34339bf0-b063-4045-afd0-40fb69922f02`

**Characters:** 151

```text
- [23] Romain Paulus, Caiming Xiong, and Richard Socher. A deep reinforced model for abstractive summarization. arXiv preprint arXiv:1705.04304 , 2017.
```

### Child 6

**Child ID:** `13e19f21-7d6f-4938-a463-5c3200d2ce9b`

**Characters:** 87

```text
- [24] Ofir Press and Lior Wolf. Using the output embedding to improve language models.
```

### Child 7

**Child ID:** `67853b1e-15b7-4bc2-acf5-d591850773d3`

**Characters:** 39

```text
arXiv preprint arXiv:1608.05859 , 2016.
```

### Child 8

**Child ID:** `f4aac34e-40ae-447f-865f-600f358b5b97`

**Characters:** 117

```text
- [25] Rico Sennrich, Barry Haddow, and Alexandra Birch. Neural machine translation of rare words with subword units.
```

### Child 9

**Child ID:** `a3437e51-09bd-482f-819e-f179636a083a`

**Characters:** 39

```text
arXiv preprint arXiv:1508.07909 , 2015.
```

---

# Parent 56

**Parent ID:** `65b51a75-afd5-4ca5-81d8-5eafdcc423fe`

**Characters:** 932

**Children:** 12

## Parent Content

```text
- [26] Noam Shazeer, Azalia Mirhoseini, Krzysztof Maziarz, Andy Davis, Quoc Le, Geoffrey Hinton, and Jeff Dean. Outrageously large neural networks: The sparsely-gated mixture-of-experts layer. arXiv preprint arXiv:1701.06538 , 2017.
- [27] Nitish Srivastava, Geoffrey E Hinton, Alex Krizhevsky, Ilya Sutskever, and Ruslan Salakhutdinov. Dropout: a simple way to prevent neural networks from overfitting. Journal of Machine Learning Research , 15(1):1929-1958, 2014.
- [28] Sainbayar Sukhbaatar, arthur szlam, Jason Weston, and Rob Fergus. End-to-end memory networks. In C. Cortes, N. D. Lawrence, D. D. Lee, M. Sugiyama, and R. Garnett, editors, Advances in Neural Information Processing Systems 28 , pages 2440-2448. Curran Associates, Inc., 2015.
- [29] Ilya Sutskever, Oriol Vinyals, and Quoc VV Le. Sequence to sequence learning with neural networks. In Advances in Neural Information Processing Systems , pages 3104-3112, 2014.
```

## Children

### Child 1

**Child ID:** `aa8cc6bb-4715-45c2-a934-3f24d17255dc`

**Characters:** 232

```text
- [26] Noam Shazeer, Azalia Mirhoseini, Krzysztof Maziarz, Andy Davis, Quoc Le, Geoffrey Hinton, and Jeff Dean. Outrageously large neural networks: The sparsely-gated mixture-of-experts layer. arXiv preprint arXiv:1701.06538 , 2017.
```

### Child 2

**Child ID:** `1cdd7779-c574-47af-9beb-cd90a6d73a91`

**Characters:** 232

```text
- [27] Nitish Srivastava, Geoffrey E Hinton, Alex Krizhevsky, Ilya Sutskever, and Ruslan Salakhutdinov. Dropout: a simple way to prevent neural networks from overfitting. Journal of Machine Learning Research , 15(1):1929-1958, 2014.
```

### Child 3

**Child ID:** `e32518af-5682-47e5-9a60-3edd5ed455ff`

**Characters:** 100

```text
- [28] Sainbayar Sukhbaatar, arthur szlam, Jason Weston, and Rob Fergus. End-to-end memory networks.
```

### Child 4

**Child ID:** `341a9ff7-fe77-45b7-9115-a4ea9c92cf5d`

**Characters:** 5

```text
In C.
```

### Child 5

**Child ID:** `eaf3ba4e-01eb-47a9-b119-b703b8f0722a`

**Characters:** 10

```text
Cortes, N.
```

### Child 6

**Child ID:** `ffaf9f45-6b1d-40de-8c99-6a6fc47ef87d`

**Characters:** 2

```text
D.
```

### Child 7

**Child ID:** `ee7a2736-c5d1-45e4-ba0a-17ea99d0fcad`

**Characters:** 15

```text
Lawrence, D. D.
```

### Child 8

**Child ID:** `b65ce3a9-c815-4438-8841-bbf4589baba6`

**Characters:** 7

```text
Lee, M.
```

### Child 9

**Child ID:** `0d55badb-d0be-4f08-9e3c-7232590db639`

**Characters:** 106

```text
Sugiyama, and R. Garnett, editors, Advances in Neural Information Processing Systems 28 , pages 2440-2448.
```

### Child 10

**Child ID:** `2df71ad2-a870-49fa-b827-d78ce00adaf7`

**Characters:** 30

```text
Curran Associates, Inc., 2015.
```

### Child 11

**Child ID:** `58891072-15f1-43af-b62d-4a88d5c0e95a`

**Characters:** 105

```text
- [29] Ilya Sutskever, Oriol Vinyals, and Quoc VV Le. Sequence to sequence learning with neural networks.
```

### Child 12

**Child ID:** `d5244516-a8cd-47ed-8d7c-7ee07d0fad3c`

**Characters:** 77

```text
In Advances in Neural Information Processing Systems , pages 3104-3112, 2014.
```

---

# Parent 57

**Parent ID:** `448575d3-655d-4e05-8a81-290c098bc7f4`

**Characters:** 650

**Children:** 6

## Parent Content

```text
- [30] Christian Szegedy, Vincent Vanhoucke, Sergey Ioffe, Jonathon Shlens, and Zbigniew Wojna. Rethinking the inception architecture for computer vision. CoRR , abs/1512.00567, 2015.
- [31] Yonghui Wu, Mike Schuster, Zhifeng Chen, Quoc V Le, Mohammad Norouzi, Wolfgang Macherey, Maxim Krikun, Yuan Cao, Qin Gao, Klaus Macherey, et al. Google's neural machine translation system: Bridging the gap between human and machine translation. arXiv preprint arXiv:1609.08144 , 2016.
- [32] Jie Zhou, Ying Cao, Xuguang Wang, Peng Li, and Wei Xu. Deep recurrent models with fast-forward connections for neural machine translation. CoRR , abs/1606.04199, 2016.
```

## Children

### Child 1

**Child ID:** `2b2e4c30-b9eb-4bf8-80a9-5802fd730ece`

**Characters:** 154

```text
- [30] Christian Szegedy, Vincent Vanhoucke, Sergey Ioffe, Jonathon Shlens, and Zbigniew Wojna. Rethinking the inception architecture for computer vision.
```

### Child 2

**Child ID:** `0dd4424a-e86e-4a63-8037-976a516cb92a`

**Characters:** 28

```text
CoRR , abs/1512.00567, 2015.
```

### Child 3

**Child ID:** `def45d7d-8ece-498e-bb42-31f1834fe14e`

**Characters:** 251

```text
- [31] Yonghui Wu, Mike Schuster, Zhifeng Chen, Quoc V Le, Mohammad Norouzi, Wolfgang Macherey, Maxim Krikun, Yuan Cao, Qin Gao, Klaus Macherey, et al. Google's neural machine translation system: Bridging the gap between human and machine translation.
```

### Child 4

**Child ID:** `15c04a31-b9ea-46ae-a116-4976e0200dd2`

**Characters:** 39

```text
arXiv preprint arXiv:1609.08144 , 2016.
```

### Child 5

**Child ID:** `ae20bb6a-3e6b-406c-aa40-68492aecce67`

**Characters:** 145

```text
- [32] Jie Zhou, Ying Cao, Xuguang Wang, Peng Li, and Wei Xu. Deep recurrent models with fast-forward connections for neural machine translation.
```

### Child 6

**Child ID:** `476952a0-720e-48d3-a1d0-4ab7f4b6a330`

**Characters:** 28

```text
CoRR , abs/1606.04199, 2016.
```

---

