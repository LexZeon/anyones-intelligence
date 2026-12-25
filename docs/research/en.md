# Anyone's Intelligence

**English** | [简体中文](zh-CN.md)

**Version 1.1.0** · Recorded: **2026-12-24 19:20:00 PST (UTC−08:00)**

Documentation version · America/Los_Angeles · [Version history](../../CHANGELOG.md)

## 1 Abstract

**【Research aim】**

### Key points

- **What I want to study**
  - Learn about artificial intelligence and use my proposed cognitive chain as a reference for language-model prototypes that simulate cognition.
  - Draw inspiration from the philosophy of language, linguistics, and Lacanian psychoanalysis to develop my own theory and attempt to implement it in a new kind of language model.
  - Work toward reliable understanding, deeper understanding of art, culture, and politics, independent thinking, and innovative problem-solving.
  - Explore the possibility of consciousness in models and ways to eliminate hallucinations and black-box opacity.
- **【Philosophical position / Author's hypothesis】My starting point**
  - Feelings, memory, understanding, and the effects of language in society must ultimately be traced back to the physical world.
  - Quantification is central to translating this chain into model mechanisms, including changes in state and how memory connections form, strengthen, and contribute.
- **【Author's hypothesis】The chain I propose**
  - Begin with innate mechanisms and establish connections through experience, learning, and memory.
  - Words and relations connect different memories. Memory weights and the current physiological state jointly influence how much each connection contributes.
  - Feelings and language continually influence one another. This interaction forms understanding and ultimately leads back to physiological responses and behavior.
- **【Imagination / analogy】How I picture it**
  - The x-axis represents the unfolding of a chain. Higher positions on the y-axis are more abstract and more cofoundational.
  - Multiple curves begin at a low level, rise, intersect, and return to a low level. I borrow the names of three registers to describe these levels, and this network also strikes me as very much like a Transformer.

### Narrative

Anyone's Intelligence is my project for learning about artificial intelligence and exploring simulated cognition in language models. Drawing inspiration from the philosophy of language, linguistics, and Lacanian psychoanalysis, I hope to develop my own theory through study and research, use my proposed cognitive chain to guide language-model prototypes, and explore AI that is more reliable and easier to understand.

**【Philosophical position / Author's hypothesis】** I believe that feelings and understanding must ultimately be traced back to the physical world. I want to construct or simulate a chain that starts with innate mechanisms and bodily states, passes through experience, memory, language, and abstract relations, and returns to the body and behavior. My research focuses on using this chain as a reference, translating its changes in state and relational structure into quantifiable model mechanisms, and exploring how to implement simulated cognition.

**【Imagination / analogy】** I picture a network of curves that rise, fall, and intersect. It reminds me of linguistic structure and of the Transformer. The sections below first explain where these ideas came from, then develop my hypothesis step by step.

> **How to read this page:** “Imagination / analogy” preserves intuitions and metaphors without asserting equivalence. “Author's hypothesis” identifies the mechanisms and project-specific definitions I propose. “Scholarly note” presents sourced theories, technical definitions, or empirical observations; it does not automatically imply scholarly consensus or validation of my hypothesis. A label beneath a heading applies to that section unless a local label says otherwise. The label “Imagination / analogy” is distinct from the Imaginary in the theory.
>
> All figures are conceptual illustrations, not measurements or simulation results. There are currently no experimental findings that validate the hypothesis as a whole.

## 2 My personal account

**【Personal account】**

### Key points

- **I have wanted to understand the world since childhood**
  - I explored physics, chemistry, biology, mathematics, quantum mechanics, and geography to build a rational understanding of the world.
  - I also studied art history, art, philosophy, literature, history, politics, psychology, and human geography.
- **Why I keep learning**
  - I have explored many subjects without studying every one in depth.
  - My strongest motivation is a fear of “going through life without understanding it,” more than the ambition to master one problem and achieve something in a single field.
- **Two kinds of experience, and a sense of division**
  - I enjoy quantification, logic, and causal explanation, as well as the emotion and ambiguity that the arts and humanities bring.
  - I believe the world is physical, yet I always encounter it as an “I” with a body and feelings.
  - **【Imagination / analogy】** “A rational virtual machine running on an emotional host operating system” is my metaphor for this division.
- **The turning point Lacan offered**
  - “The linguistic structure of the unconscious” suggested a way to connect these experiences.
  - I want to develop my own theory from this inspiration.
- **Research priorities and personal motivation**
  - My priority is learning about AI and looking outward to study intelligence and language models.
  - Looking inward to understand myself is a personal motivation that accompanies the research.
  - I want to record insights, observations, and questions from everyday life and gradually develop them into research material.

### Narrative

I have been curious since childhood and have wanted to understand the world. I studied physics, chemistry, biology, mathematics, quantum mechanics, and geography, trying to build a rational understanding of it. I also studied art history, art, philosophy, literature, history, politics, psychology, and human geography. I have explored all these areas and formed some initial understanding, but I have not studied every subject in great depth.

Perhaps what drives me most is a fear of “going through life without understanding it,” more than the ambition to focus on one problem and achieve something in a single field. I enjoy the clarity of a rational world: things can be quantified, logical relationships can be identified, and causes can be investigated. I also enjoy the ambiguity, mixed with emotion, that comes from art, the humanities, and what I loosely call “metaphysical knowledge.”

**【Philosophical position】** I have always understood the world as physical. I therefore believe that even what feels emotional, ambiguous, or difficult to articulate should ultimately admit some form of causal explanation and quantification. Yet the one encountering the world is always “I”: someone with a body, emotions, and a history of their own. **【Imagination / analogy】** “A rational virtual machine running on an emotional host operating system” expresses the division I once felt and my uncertainty about it.

When I encountered philosophy, especially Lacanian psychoanalysis and its account of the unconscious and linguistic structure, I suddenly saw a possible connection. Feelings, language, and the body seemed traceable along a chain. I hope to follow this inspiration and develop my own explanation.

I know that artificial intelligence is the result of many people's collective work and dedication. On my own, I am very unlikely to achieve a goal as ambitious as “bringing an AI with cognition into existence.” Still, I want to learn about AI and look outward to study how intelligence forms and how models can be implemented. Looking inward to understand myself is a personal motivation alongside that work. A new understanding of an event, a sudden connection, or a feeling I cannot make sense of is worth preserving, both for later reflection and organization and for collaborators and AI assistants to read.

![Figure 1. Sources of understanding and the direction of AI research](../../assets/figures/en/01_intellectual_roots.svg)

**【Personal account / Conceptual organization】** Figure 1 organizes the sources of my learning and reflection and their convergence on AI research; it is not a dated timeline. [Editable source](../../assets/figures/en/01_intellectual_roots.drawio)

## 3 How I understand Anyone's Intelligence

**【Research aim】**

### Key points

- **Learning about AI is the main thread**
  - Study AI and language models, and explore prototype implementations.
  - Use my proposed cognitive chain as a reference for exploring simulated cognition through quantification and model implementation.
  - On that basis, explore language-model representations, learning, and operating mechanisms.
- **My long-term aims**
  - Enable reliable understanding, reduce hallucinations, and ultimately attempt to eliminate them.
  - Make model operation understandable and inspectable, progressively eliminate black-box opacity, and improve safety in use.
  - Explore the possibility of models developing “consciousness” and a deep understanding of art, culture, and politics.
  - Explore independent thinking and the ability to propose innovative solutions.
- **Questions the model should address**
  - How can a model simulate the interaction between feelings and language, and the contribution of memory to understanding?
  - How can the relationships between state, memory, and choice in this chain be translated into model mechanisms?
  - **【Imagination / analogy】** The Transformer offers a reference for networks and weights; the final architecture remains open.
- **Development boundaries**
  - Prototypes should operate offline by default, with restrictions on network access and local agent capabilities.
  - These are design requirements. Actual permission controls still need to be implemented and verified.

### Narrative

For me, Anyone's Intelligence is first a project for learning about AI and studying language models. Its central direction is to use my proposed cognitive chain as a reference for implementing simulated cognition in a language model. I hope to translate the formation of connections, differences in weight, and effects of state into quantifiable, executable model mechanisms, then use prototypes to explore how they jointly contribute to cognition.

I want the model to understand, eliminate hallucinations, make its internal operation easier to inspect, and progressively eliminate black-box opacity. I also want it to understand art, culture, and politics in depth, think independently, propose innovative solutions, and open up the possibility of “consciousness.” These are long-term aims. A model's fluent explanation of itself does not establish that it is conscious or that its explanation faithfully represents its internal mechanisms.

**【Imagination / analogy】** The Transformer gives me a reference for expressing networks and weights, but I have not selected it as the project's architecture. **【Research aim】** Development must also account for safety: prototypes should be offline by default, with network access and local agent capabilities restricted through actual permission controls and verification.

![Figure 2. Research direction from a cognitive chain to model simulation](../../assets/figures/en/02_research_direction.svg)

**【Research aim / Conceptual organization】** Figure 2 distinguishes inspiration, quantification and prototype implementation, and long-term aims. Arrows indicate research direction, not achieved capabilities. [Editable source](../../assets/figures/en/02_research_direction.drawio)

## 4 Why I believe quantification is possible

**【Philosophical position / Author's hypothesis】**

### Key points

- **My physicalist starting point**
  - Feelings and understanding occur in the physical world and should ultimately admit some form of causal explanation and quantification.
  - Language and social judgments also affect physiology through experience, learning, and memory.
- **The causal chain I want to construct or simulate**
  - Experiences or inputs produce physiological changes that contribute to memory encoding and the formation of associative structures.
  - Later inputs evoke memories through existing connections, influencing the current physiological state and behavioral choice.
- **Two examples of how physiological responses contribute to memory**
  - **When eating sweets:** A preference for sugar and the physiological responses to eating contribute to the formation of related memories. I use changes in dopamine to illustrate this process.
  - **When mocked for being fat:** The stress response contributes to memory encoding. In my hypothesis, physiological changes involving cortisol and adrenaline increase the memory's base weight, making it easier to recall through association later.
- **Quantification for model implementation**
  - Aim: use this chain and its relational structure as a reference for implementing simulated cognition in a model.
  - States: draw on the roles of physiology during an experience and in the present to explore representations and changes of state in the model.
  - Associative structures: quantify how memories connect, how connections form and strengthen, and how much each contributes.
  - Specific model correspondences, quantification methods, and implementation details are not developed in this account.

### Narrative

I believe that feelings and understanding must ultimately be traced back to the physical world, so quantification is central to this research. In my hypothesis, descriptions such as “liking,” “fear,” and “avoidance” can be traced to physiological processes, while language and social judgments act on the body through the associative structure of memory. This chain provides a reference for simulated cognition in a model: I hope to translate its changes in state and relational structure into quantifiable, executable mechanisms.

Eating sweets was my initial example. Imagine someone who likes sweets: eating is accompanied by physiological changes, such as changes in dopamine, and memories form. This person has also been mocked for being fat, connecting that experience to the accompanying bodily responses. Later, on hearing “sweets make you fat,” the word “fat” may evoke the earlier memory, produce fear and avoidance, and lead them not to eat the sweet. Through experience, learning, and memory, language in society enters the physical causal chain I want to trace.

I use dopamine, cortisol, and adrenaline to make this idea concrete, not to present these simplified examples as established physiological laws. “The higher a hormone level, the stronger the memory” cannot simply be treated as a universal conclusion. These physiological mechanisms provide a reference for modeling; my research focuses on drawing on this chain and its relational structure to implement simulated cognition in a language model.

Associative structures are also central to quantification. Why does a word make a particular experience easier to recall? Why can the same information affect different people differently, or affect the same person differently in different states? These questions offer clues for modeling. I hope to use the way connections form, strengthen, and contribute under changing states as a reference for simulating this chain in a model.

![Figure 3. Reference chain and model simulation: correspondences to be explained](../../assets/figures/en/03_chain_to_model.svg)

**【Author's hypothesis / Modeling direction】** Figure 3 places the reference chain alongside the intended model simulation. Specific representations, functions, and component correspondences remain to be explained. [Editable source](../../assets/figures/en/03_chain_to_model.drawio)

## 5 My theory, step by step

### 5.1 The innate foundation

**【Author's hypothesis】**

#### Key points

- **Meaning and role**
  - Foundation consists of innate mechanisms with genetic and physiological bases, such as feeding and seeking benefit while avoiding harm.
  - It provides the basis on which later experiences influence behavior. Its drives do not derive entirely from recalling other memories.
- **Its relationship to acquired experience**
  - Seeking benefit and avoiding harm have an innate basis.
  - Which particular things are approached or avoided can be influenced by learning and memory.

#### Narrative

In my hypothesis, foundation refers to innate mechanisms with genetic and physiological bases. Hunger drives feeding, and tendencies to seek benefit and avoid harm influence responses. These provide the basis on which acquired experience acts; not every drive must first be explained through another memory.

In the sweets example, avoiding pain has an innate basis, whereas the association between sweets and something to avoid involves acquired experience. I hope to draw on the joint action of these foundational mechanisms, learning, and memory to implement simulated cognition in a model.

### 5.2 Forming understanding through existing memories

**【Author's hypothesis】**

#### Key points

- **Understanding and Cofoundational knowledge**
  - Understanding something requires explaining it through other memories.
  - I use Cofoundational knowledge to describe this process of forming explanations through existing memories and connections.
  - This is my use of the term within the project, not a definitive account of an established term in the literature.
- **The interaction between feelings and language**
  - A word can connect a past experience to the current situation and change how someone feels.
  - Feelings, in turn, influence which contents are more likely to contribute to understanding, allowing new understanding to form.

#### Narrative

When I understand something, I need to draw on other memories and find connections that can explain it. I use Cofoundational knowledge to express this process: new information is interpreted through existing connections, and existing memories contribute to a new understanding.

Feelings and language continually influence one another. A word connects a past experience to what is happening now, changing the current feeling; that feeling then influences which contents are more likely to contribute to understanding. This ongoing interaction is a cognitive process I hope to simulate in a model.

### 5.3 Physiological state during memory encoding and a memory's base color

**【Author's hypothesis】**

#### Key points

- **Memory encoding and base weight**
  - Base weight describes the weight a memory acquires during encoding, which influences its tendency to be recalled later.
  - The physiological state during encoding contributes to the formation of this base weight.
  - When someone is mocked for being fat, a stronger stress response increases the memory's base weight, making it easier to recall through association.
- **A memory's “base color”**
  - I use this term for the feelings a memory carries—its affective tone—such as anxiety or fear.
  - It relates to later avoidance responses, which in turn connect to innate tendencies to seek benefit and avoid harm.

#### Narrative

Imagine someone being mocked for being fat. In my hypothesis, physiological changes involving cortisol, adrenaline, and related processes contribute to memory encoding. The experience acquires a higher base weight and becomes easier for relevant cues to evoke later. This is one step in connecting experience, the body, and memory.

I use “base weight” to describe the memory's tendency to be recalled later, and “base color” to describe the feelings it carries. Here, that base color may be anxiety or fear, associated with responses that avoid pain.

> **【Scholarly note | Empirical observation】Stress and memory**
>
> Schwabe and Wolf (2014) studied memory retrieval: retrieval performance was impaired 25 and 90 minutes after stress, although cortisol had returned to baseline by 90 minutes. This indicates the need to distinguish tasks and stages when discussing stress and memory. The experiment did not test my proposed mechanism linking physiological state during encoding to base weight, so it cannot directly confirm or refute that mechanism. [Original paper](https://www.psy.uni-hamburg.de/arbeitsbereiche/kognitionspsychologie/publikationen-alt/schwabe2014a-cabn.pdf)

![Figure 4. Memory encoding, physiological state, base weight, and affective tone](../../assets/figures/en/04_memory_encoding.svg)

**【Author's hypothesis / Conceptual illustration】** Figure 4 distinguishes experience, physiological state, base weight, and affective tone. Arrows represent proposed influences, not fixed physiological laws or a weight formula. [Editable source](../../assets/figures/en/04_memory_encoding.drawio)

### 5.4 How words and relations connect different memories

**【Author's hypothesis】**

#### Key points

- **Shared words and relations**
  - The term “word” also points toward tokens in a model.
  - Different memories connect through shared words or relations.
  - “Fat” can connect “sweets make you fat” with “being mocked for being fat.”
- **【Imagination / analogy】The resemblance to a Transformer**
  - This process reminds me of a Transformer: through their relations to other content, words / tokens influence the weights with which relevant memories contribute to current understanding.
  - “Fat” connects different experiences and makes the memory of being mocked more likely to contribute to the current process. This is how I picture the resemblance.
- **Causal associations and relation multipliers**
  - “Fat—being mocked” becomes a causal association through experience and influences later associations.
  - I use “multiplier” to describe how this relation acts on a memory's base weight and influences its contribution to the current process.
  - This is a learned and remembered causal association. Whether it corresponds to external facts is a separate question.
- **Terminology**
  - “Word / token” describes linguistic connections here; this account has not yet specified tokenization or model representations.

#### Narrative

If someone already remembers being mocked for being fat, then learns that “sweets make you fat,” the word “fat” becomes a connecting point. The term “word” also points toward tokens in a model. When they encounter sweets later, the relevant information may follow this connection and evoke the memory of being mocked.

**【Imagination / analogy】** This process reminds me of a Transformer: through their relations to other content, words / tokens influence how much relevant memories contribute to current understanding. Connections between memories and their weighted contribution are what lead me to this analogy; specific correspondences with model components remain to be explained.

A memory has a base weight formed through experience, while the association between current information and that memory further influences how much it contributes. I use “multiplier” to describe how the relation acts on the base weight. In this example, the remembered causal association between “fat” and “being mocked” makes the relevant memory more likely to contribute to the current process. Whether this remembered causal association matches external facts is a separate question.

### 5.5 How multiple connections jointly contribute to a current response

**【Author's hypothesis】**

#### Key points

- **Activation is not a simple switch**
  - Activating one connection does not mean all other connections become dormant.
  - Multiple connections contribute at the same time, and weights concern how much influence each has.
- **【Imagination / analogy】Another point of reference in the Transformer**
  - I also see the joint contribution of multiple connections with different weights as a process resembling a Transformer.
  - Section 5.4 focuses on how words / tokens engage relevant memories; this section focuses on how those connections contribute to different degrees and jointly influence a response.
- **Modulation by the current state**
  - Strong hunger increases the drive to eat.
  - A strong memory of being mocked may exert a stronger influence toward avoidance.
  - Behavioral choice is state-dependent: the same person facing the same sweet may choose differently because their current state differs.

#### Narrative

I understand activation as a matter of degree. When someone faces a sweet, experiences related to eating and memories of being mocked can contribute together. Weights influence the degree to which each connection contributes.

**【Imagination / analogy】** This also reminds me of a Transformer, from a different angle than the preceding section. That section focuses on connections between words / tokens and relevant memories; here, the focus is on the weighted, joint contribution of multiple connections. How the current state modulates this contribution is a relationship I hope to simulate in a model; this account does not yet map it to specific Transformer computations.

The current physiological state also modulates this process. When someone is very hungry, the drive to eat is stronger; when the memory of being mocked is strong, avoidance may exert more influence. Behavioral choice is therefore state-dependent: the same person facing the same sweet can reach different outcomes. I hope to use this state dependence as a reference for quantifying and simulating the joint influence of memory weights and current state on a model's choices.

### 5.6 Using x and y to represent unfolding and abstraction

**【Author's hypothesis】**

#### Key points

- **The x-axis: the unfolding of a chain**
  - It has no specific unit at this stage and is not equivalent to a time axis with fixed intervals.
  - It also helps describe how these processes unfold repeatedly within a person's history.
- **The y-axis: degree of abstraction**
  - Lower positions are close to foundation; higher positions are more abstract and more cofoundational.
  - More intermediate words and connections, and longer, more complex chains, correspond to higher levels.
- **【Imagination / analogy】The shape of a curve**
  - It starts at a low level, rises in the middle, and returns to a low level.
  - Its shape expresses a relationship without assuming a particular function, distance, or numerical value.

#### Narrative

I use the x-axis to represent how a chain unfolds, without specifying a unit yet. I also use it to represent a person's history of repeatedly going through these processes. The y-axis represents abstraction: lower positions are close to foundation, while higher positions are more cofoundational, involving more intermediate words and connections and longer, more complex chains.

**【Imagination / analogy】** In a two-dimensional plot, I imagine a curve starting low, rising through abstract relations, and returning to physiological responses and behavior at a lower level. The body and abstract understanding can then be traced along the same chain. The curve's rise and fall express this idea; they are not a function that has already been derived.

### 5.7 The Symbolic, the Imaginary, and the Real

**【Author's hypothesis】**

#### Key points

- **The Symbolic: highest and most abstract**
  - In the example, it is the relation “sugar—mockery,” with “fat” providing a connection.
- **The Imaginary: connecting the upper and lower levels**
  - “If I eat sweets again, I will be mocked again.”
  - An abstract relation is placed in an imagined situation involving oneself, connecting the Symbolic and the Real.
- **The Real: close to foundation**
  - The concrete physiological states and responses of the present, such as hunger and hormonal changes.
  - Memory and imagination can affect these states, which then influence behavior.
- **Where the terms come from**
  - I borrow Lacan's three names and give them meanings within this project.
  - The physiological interpretation and vertical ordering here belong to my hypothesis.

#### Narrative

I borrow the names Symbolic, Imaginary, and Real to divide the y-axis into three broad levels. The Symbolic is highest and most abstract. In this example, “sugar—mockery” expresses an abstract relation, while “fat” connects contents from different experiences.

The Imaginary connects the upper and lower levels. “If I eat sweets again, I will be mocked again” places that relation in a situation involving oneself. This imagined situation can produce fear and physiological changes, influencing whether the person continues to eat sweets. The Real, as I use it here, means the concrete bodily states and responses of the present. The chain therefore passes through words and relations, through imagination involving oneself, and back into physiology and behavior.

> **【Scholarly note | Lacanian theory】The names of the registers and their use here**
>
> In the December 10, 1974 lecture of *RSI*, Lacan proposed approaching the Real from the perspective of the “strictly unthinkable.” This differs from my interpretation of the Real as the current physiological state. The vertical ordering and physiological mapping of the three registers in this project should be read according to my definitions. [Original excerpt](https://www.freud-lacan.com/documents-ged/extraits-du-seminaire-xxii-de-jlacan-rsi-2/)

![Figure 5. A single chain from physiological state through abstract relations and imagination, returning to physiology and behavior](../../assets/figures/en/01_single_chain.svg)

**【Imagination / analogy | Conceptual illustration】** Figure 5 shows one chain unfolding. Its endpoints are concrete states, while foundation below them represents innate mechanisms. Coordinate positions, layer widths, and curve shape are conceptual only. [Editable source](../../assets/figures/en/01_single_chain.drawio)

### 5.8 Different chains intersecting at different levels

**【Author's hypothesis】**

#### Key points

- **An intersection represents a connection**
  - Different memories connect through shared words or relations.
  - “Fat” links information about sweets with a memory of being mocked.
- **Multiple chains form a network**
  - Connections can occur at different levels and contribute to the current process to different degrees.
  - Intersections in the figure represent memory connections, not measured statistical correlations or external causal effects.

#### Narrative

Different memories connect through shared words or relations, represented in the plot as intersecting curves. “Fat” connects eating sweets with being mocked, allowing contents formed in different situations to contribute to the same response.

These connections can occur at different levels and gradually form a network. Weights and the current state jointly influence how much each connection contributes. Intersections represent these connections, while some intermediate processes are omitted for now.

![Figure 6. Different memory chains connected at different levels through shared words and relations](../../assets/figures/en/02_intersecting_memory_chains.svg)

**【Imagination / analogy | Conceptual illustration】** Figure 6 uses colors and line styles to trace different memory chains and filled nodes to mark shared words or relations. Colors and line styles distinguish origins, not mutually exclusive modules. [Editable source](../../assets/figures/en/02_intersecting_memory_chains.drawio)

### 5.9 Foundation and the Real shaped by experience

**【Author's hypothesis】**

#### Key points

- **Foundation consists of innate mechanisms**
  - A shared human basis, such as feeding and seeking benefit while avoiding harm.
  - **【Imagination / analogy】** I use “everyone” or “the infant” to express this starting point.
- **The Real is the current state carrying a history of experience**
  - Innate mechanisms influence it, as do memory, learning, and imagination.
  - **【Imagination / analogy】** I use “a person after ‘castration’” as a metaphor for someone whose history already includes many such chains.
- **Returning to a lower level does not erase experience**
  - A fall in y represents a return to physiological responses and behavior.
  - Earlier experiences still influence later processes, so the Real is close to foundation without being identical to it.

#### Narrative

Foundation and the Real are close, but they are not the same. Foundation consists of innate mechanisms; the Real is a person's concrete bodily state and responses in the present. That person already has experiences and memories and is influenced by imagination, so their current state carries a history.

**【Imagination / analogy】** I have used “the infant” and “a person after ‘castration’” to express this distinction. In my diagram, the latter more directly means someone whose history already includes many such chains. These are metaphors that help me articulate the idea, not grounds for deriving additional developmental stages or conclusions about Lacanian theory.

Whatever abstract relations a chain has passed through, it ultimately returns to the body and behavior. It does not thereby return to a state untouched by experience. This is why I place the Real near foundation without merging the two.

![Figure 7. Innate foundation and current state after experience](../../assets/figures/en/07_foundation_and_history.svg)

**【Author's hypothesis / Conceptual illustration】** Figure 7 distinguishes innate foundation, experience, and current state. Experience continues to matter; proximity to foundation does not mean a blank starting point. [Editable source](../../assets/figures/en/07_foundation_and_history.drawio)

### 5.10 My analogies and imagined structures

**【Imagination / analogy】**

#### Key points

- **This network looks very much like a Transformer to me**
  - Words and other contents form a network through connections, and weights influence how much the relevant contents contribute.
  - “Fat” making a memory of being mocked more likely to contribute to the current process is an example of this resemblance.
  - Different inputs and current states engage different connections, suggesting a possible relationship to language models.
- **A rational virtual machine and an emotional host operating system**
  - This metaphor expresses the division I once felt and prompted me to seek connections between feelings, language, and physical processes.
- **Linguistic structure and a network of curves**
  - “The linguistic structure of the unconscious” is an important inspiration from which I want to develop my own explanation.
  - Rising, falling, and intersecting curves bring physiology, memory, abstraction, and behavior together, while successive rounds leave a history of experience.
- **What these imagined structures do**
  - Preserving these imagined structures helps trace how questions and hypotheses formed and suggests directions for further research.
  - Resemblance is not yet a choice of architecture, a correspondence between components, or evidence of implementation.

#### Narrative

This network looks very much like a Transformer to me. A word can engage other contents, different connections carry different weights, and those weights influence what contributes to the present response. For example, “fat” makes a memory of being mocked easier to recall. Examples like this are how I began connecting my imagined memory network with language models.

I want to preserve this sense of resemblance and keep asking: what correspondences and differences might exist between the words, memories, connections, and weights involved in understanding and those in existing language models?

“A rational virtual machine running on an emotional host operating system” and the movement from “the infant” to “someone whose history already includes many such chains” helped me articulate my questions. “The linguistic structure of the unconscious” then suggested a route connecting them. I want to preserve these ideas as they emerged while leaving room for further explanation and revision.

> **【Scholarly note | Technical definition】Attention in the Transformer**
>
> The original paper describes attention as a weighted sum of value vectors, with weights calculated from the compatibility of queries and keys. This is the technical mechanism behind the reference; establishing correspondences with experience, memory, and physiological states is my own research question. [Vaswani et al., §3.2](https://arxiv.org/html/1706.03762v7#S3.SS2)

> **【Scholarly note | Lacanian theory】The unconscious and linguistic structure**
>
> In the January 10, 1962 lecture of *Seminar IX*, Lacan discusses thoughts at the level of the unconscious as having, at a certain level, a structure like language, while also noting that they are not readily expressed in ordinary language. This is a psychoanalytic theoretical claim. The memory weights, physiological chains, and proposed path toward quantification in this project are my extensions. [English translation, p. 76](https://www.lacaninireland.com/web/wp-content/uploads/2010/06/THE-SEMINAR-OF-JACQUES-LACAN-IX.pdf#page=76)

![Figure 8. Two angles of the analogy between memory networks and the Transformer](../../assets/figures/en/08_transformer_analogy.svg)

**【Imagination / analogy and scholarly comparison】** Figure 8 separates word / token associations in Section 5.4 from weighted joint contribution in Section 5.5, alongside Transformer attention. The two sides do not establish component equivalence. [Editable source](../../assets/figures/en/08_transformer_analogy.drawio)

### 5.11 Putting the sweets example together

**【Author's hypothesis】**

#### Key points

- **Basic drives and prior experience**
  - Innate mechanisms such as feeding and seeking benefit while avoiding harm provide the foundation. Current hunger influences the drive to eat.
  - Imagine someone who has been mocked for being fat. Their physiological state at the time increases the memory's base weight and leaves anxiety and fear as its base color.
- **Learning and connection**
  - They later learn that “sweets make you fat.” “Fat” connects information about sweets with the memory of being mocked.
  - “Sugar—fat—mockery” forms a chain of words and relations. I use a relation multiplier to describe how these connections act on the memory's base weight.
- **Imagination, physiology, and behavior**
  - Imagining “If I eat sweets again, I will be mocked again” produces fear and physiological responses that influence avoidance behavior.
  - Connections related to eating and avoidance contribute together. Weights and the current state jointly influence the outcome.
  - In this example, the person does not eat the sweet. A change in state may change the outcome.

#### Narrative

Putting the preceding ideas back into one example: someone has innate mechanisms for feeding and for seeking benefit while avoiding harm, and has also been mocked for being fat. In my hypothesis, physiological changes at the time increased the memory's base weight and left anxiety and fear as its base color. Later, they learn that “sweets make you fat,” and “fat” connects this statement with the earlier experience.

When they encounter sweets again, the “sugar—fat—mockery” connection contributes to the response, with a relation multiplier describing how these connections act on the memory's base weight. They may imagine, “If I eat sweets again, I will be mocked again,” producing fear and associated physiological changes. The innate tendency to seek benefit and avoid harm acts on behavior through acquired connections. In the example I am imagining, these effects ultimately lead them not to eat the sweet.

Other connections continue to contribute. If the person is very hungry, the drive to eat also increases. Having this memory therefore does not mean they will always refuse sweets. I hope to draw on this process to quantify each connection's contribution and its variation with the current state in a model, as part of simulating cognition.

![Figure 9. The same relational network contributing to responses to different degrees under different physiological states](../../assets/figures/en/03_state_dependent_participation.svg)

**【Imagination / analogy | Conceptual illustration】** Figure 9 shows two possible distributions of contribution. Line width qualitatively indicates stronger or weaker contributions, not probabilities, percentages, or calculated results. All paths remain present, and no inevitable behavioral winner is specified in advance. [Editable source](../../assets/figures/en/03_state_dependent_participation.drawio)

### 5.12 Questions raised in discussion that need further explanation

**【Open questions】**

#### Key points

- **Concepts and correspondences**
  - How base weight, relation multipliers, base color, and the degree of influence on behavior relate to one another.
  - Through which specific relationships physiological states contribute to these processes.
- **Precise definitions of the axes**
  - How abstraction, the number of intermediate words, chain length, and complexity determine ordering on y.
  - How to describe unfolding along x and successive rounds more precisely.
- **Questions raised in discussion, awaiting my response**
  - How initial experiences are encoded and how this relates to understanding and foundation.
  - Whether and how physiological responses produced by imagination contribute to memory encoding again.
  - How to distinguish understanding from misunderstanding, and how high weights relate to correspondence with external facts.
  - Listing these questions does not mean I accept their premises, and the person organizing the material should not answer them on my behalf.
- **Current status and related documents**
  - Internal discussion has not yet identified a clearly established self-contradiction. This is neither a proof of consistency nor empirical support.
  - The [early research plan](../RESEARCH_PLAN.md) (in Chinese) contains candidate experiments; those designs are not established components of the hypothesis presented here.
  - See the [safety requirements](../SAFETY.md) (in Chinese) for development requirements and [AGENTS.md](../../AGENTS.md) (in Chinese) for collaboration conventions.

#### Narrative

This account has connected innate mechanisms, experience, memory, language, imagination, and bodily responses. Further explanation needs to clarify how different weights and physiological states relate, and how the axes represent abstraction and successive rounds of experience. The items listed here have not been fully developed on this page; that does not establish whether I have already formed ideas about them.

Discussion has also raised questions about initial memories, whether imagination feeds back into encoding, and the distinction between understanding and misunderstanding. These remain questions awaiting my response, not premises I have necessarily accepted. No clearly established self-contradiction has emerged in the discussion so far, but the consistency of the whole hypothesis and its empirical basis still need to be investigated separately.

## 6 From the cognitive chain to a weightless graph architecture (December 2026 update)

**【Research update / Author's hypothesis】**

### Key points

- **Why this chapter builds on Chapters 1–5 without overwriting them**
  - Chapters 1–5 record my November 2026 starting point: innate `foundation`, physiological states shaping base weight and affective base color during encoding, shared connecting nodes and relation multipliers, and intersecting curves across levels of abstraction.
  - At that stage, Sections 5.4 and 5.10 tentatively used shared surface words / tokens as connecting points and compared the network to a Transformer, while Section 5.12 left open how initial experiences enter a blank starting point, how states and weights specifically compute outcomes, and how understanding relates to interpretive bias.
- **Core advances in December 2026**
  - After dissecting modern attention mechanisms, `KV Cache`, and external memory scaffolding in practice, I pushed the framework past “resembling existing probabilistic LLMs” toward an explicit graph hypothesis aimed at eliminating dense black-box weight matrices and single-parameter `Temperature` dice-rolling.
  - This update connects pre-linguistic meaning-hash nodes, post-linguistic physical signals, an internalized sensor-butler maintaining a live multi-hormone table, a four-level dynamic chunk-fission ladder (`P1–P4`), and a three-tier hardware division (`GPU/VRAM × CPU/RAM × Disk`).
- **Epistemic and stage boundaries**
  - Everything in this chapter represents architectural hypotheses, conceptual analogies, and scholarly coordinates for comparison; no prototype implementation or empirical validation is claimed yet.

### Narrative

Chapters 1–5 preserve how my questions first took shape in November 2026 out of philosophy of language, linguistics, and Lacanian inspiration. As I subsequently studied the internal mechanics of attention, `KV Cache`, and contemporary agent memory or verifier wrappers, I saw much more sharply why today's probabilistic foundation models fall short of genuine thinking—and realized that two directions I had originally conceived separately, a low-level physiological “butler” and an associative cognitive network, could merge into a single architecture.

Rather than rewriting the earlier chapters and erasing how the theory evolved, Chapter 6 records the December 2026 architectural hypotheses in sequence: why static probabilistic distillation collapses under recursive self-improvement, how surface words decouple from explicit meaning-hash nodes, how coarse infant impressions split into structured logic across `GPU`, `CPU`, and `Disk`, and why we can start from a zero-meaning infant state to simulate full human-like affective cognition first—and then obtain calm, task-oriented AI by *subtracting* specific hormone dimensions. Each section also pairs my intuitions with related research in cognitive science, linguistics, and machine learning so readers of this repository can situate these hypotheses within existing work.

### 6.1 Rethinking high-dimensional weight matrices and external agent crutches

**【Author's hypothesis / Problem diagnosis】**

#### Key points

- **Organic neural growth vs. rigid high-dimensional matrices**
  - Functional specialization in biological brains resembles neurons growing toward patterns of blood supply and activity rather than uniformly pre-allocated, high-dimensional matrix layers.
  - Contemporary LLMs spread representations across excessively high dimensions, spending vast compute on statistical fitting and surface disambiguation rather than genuine reasoning processes; lowering redundant dimensionality redirects limited compute toward thinking itself.
- **Bare weights perform statistical word-stitching without intrinsic causal attribution**
  - Forward passes through dense weight tensors fuse pre-linguistic impressions with post-linguistic surface tokens, excelling at statistical association (predicting high-probability token continuations) while lacking intrinsic attribution—hence bare models still fail simple character counts or repeat subtle email mistakes whenever statistical priors favor the wrong pattern.
  - Standard supervised and reinforcement objectives grow weights *top-down* from human target answers rather than *bottom-up* from survival and experiential feedback.
- **Rejecting external hardcoded crutches: internalizing memory and the butler**
  - When current AI systems avoid repeating mistakes, they largely rely on external hardcoded “butler” scripts managing context, external hippocampus-like note databases recording penalty scores, or external tool branches—splitting learning completely apart from acting.
  - For genuine cognition, both hippocampal memory and the state-regulating butler must belong to the brain's own intrinsic machinery rather than standing outside it as hardcoded crutches.

#### Narrative

When I compared my memory network to a Transformer in Section 5.10, I focused on weighted connections; examining bare weight tensors more closely made clear that rigid layer-by-layer matrix multiplication only succeeds at the surface. Biological brain regions are not pre-engineered dense matrices—they emerge as neurons grow along gradients of blood supply and activity. Modern language models spread dimensions far too wide, burning compute—especially painful under constrained hardware budgets—on high-dimensional statistical smoothing rather than decomposing how thought actually works.

Strip away external scaffolding and a bare weight stack mostly performs intuitive statistical association—sliding down high-probability word sequences—without genuine causal attribution. Moreover, its representations grow downward from preset human answers. Today's agent engineering masks these limits by bolting an external hardcoded butler and an external memory database onto a frozen model, forcing learning and execution into two disconnected systems. In my view, an external Python script catching a model's hallucination does not mean the model thinks; both the butler and memory encoding must be internalized into the cognitive core itself.

> **【Scholarly note | Cognitive scaffolding and parametric boundaries】External memory wrappers vs. intrinsic attribution**
>
> Contemporary LLM agents widely rely on external memory streams, reflection logs, and tool-use wrappers to compensate for frozen weights and brittle attribution (for example, Park et al.'s 2023 *Generative Agents* architecture retrieves scored textual memory records outside model parameters to guide behavior). While effective as systems engineering, state tracking and error correction reside in external orchestration code rather than intrinsic model dynamics—reinforcing the principle in `RESEARCH_PLAN.md` that engineering wrapper gains must be evaluated separately from internal cognitive mechanisms. [Park et al., 2023](https://arxiv.org/abs/2304.03442)

### 6.2 Recursive concentration collapse and the flowing cognitive river

**【Author's hypothesis / Imagination and analogy】**

#### Key points

- **Humans as natural recursive self-improvement (RSI) systems, and RSI as distillation**
  - Humans add, revise, and prune connections daily, acting as lifelong recursive self-improvement systems.
  - Mathematically, an AI performing RSI on weights is *concentrating* pathways: pruning detours from a sixty-second reasoning trace into a compact one-second shortcut that executes faster and occasionally sparks new combinations.
- **【Imagination / analogy】The “1% perfect minor error” and the water-cup concentration law**
  - Because a probabilistic base inevitably produces rare, statistically self-consistent mistakes—“perfect minor errors” that the model treats as certain and humans cannot exhaustively filter—recursive distillation becomes fatal.
  - It is like concentrating a cup of water to make room for new water: this works only if both the initial water and every refill are `100%` pure. If even `1%` non-volatile impurity enters, repeated concentration and refilling monotonically enriches the impurity until the cup holds `100%` impurity and collapses.
- **【Imagination / analogy】From a static tensor vat to a flowing cognitive river**
  - Human minds tolerate both innate imperfections and noisy everyday inputs without collapsing because cognition is not a stagnant vat of water relying on concentration and refilling—it is a **flowing river**.
  - A river continuously takes in inputs and emits outputs, self-scouring impurities that fail against reality while depositing verified long-term regularities as riverbed sediment and supporting surface ecosystems (post-linguistic words and viewpoints). Modeling should design the *law of the flow itself*.

#### Narrative

Why can't a probabilistic language model simply reach open-ended recursive self-improvement by reflecting on its own outputs and distilling long reasoning chains into tighter weights? On paper, compressing a sixty-second tensor path into a one-second shortcut sounds appealing. Yet as long as the substrate is probabilistic, it will occasionally emit subtle, internally coherent falsehoods—what I call “perfect minor errors” that look undeniable to the model and slip past human oversight.

**【Imagination / analogy】** Think of a cup of water with finite capacity. If you concentrate the water to make room and pour fresh water in, any `1%` impurity present at the start or in the added water never evaporates; cycle after cycle, concentration drives the mixture toward `100%` impurity until the system collapses.

Human cognition escapes this fate despite constant exposure to flawed information because a living mind is never a static vat or dead ocean of frozen tensors—it is a **flowing river**. Constant inflow and outflow flush away erroneous links whenever predictions collide with real feedback; durable causal lessons settle onto the riverbed like sediment, while surface language and opinions adapt above like plankton and fish responding to rain or drought. Instead of pouring more parameters into a stagnant vat, I want to design the self-scouring flow law itself.

> **【Scholarly note | Theoretical and empirical observation】Model Collapse under recursive synthetic training**
>
> Shumailov et al. (*Nature*, 2024) demonstrated mathematically and experimentally across generative models that recursively training on model-generated data causes *Model Collapse*: finite-sample statistical approximation errors and functional expressivity errors compound across generations, progressively erasing the tails of the distribution (early collapse) before converging on degenerate, repetitive outputs (late collapse). This result formalizes why closed-loop probabilistic re-ingestion amplifies minor errors much like the water-concentration analogy above; whether an open, feedback-scoured graph avoids analogous drift remains a hypothesis requiring direct empirical testing. [Shumailov et al., Nature 2024](https://www.nature.com/articles/s41586-024-07566-y)

![Figure 10. Recursive vat collapse vs. flowing river and meaning-hash loop](../../assets/figures/en/10_vat_vs_river_and_hash_graph.svg)

**【Imagination / analogy and architecture hypothesis】** Figure 10 contrasts recursive impurity enrichment in a static weight vat with feedback scouring in a flowing river (top), and outlines the U-shaped loop decoupling surface physical signals from explicit meaning-hash nodes and hormone-tagged edges (bottom). [Editable source](../../assets/figures/en/10_vat_vs_river_and_hash_graph.drawio)

### 6.3 Decoupling words from meaning hashes, dynamic chunk fission, and three-tier hardware

**【Author's hypothesis】**

#### Key points

- **Revising Section 5.4: completely decoupling surface “words” (post-linguistic) from “meanings” (pre-linguistic)**
  - Rather than using polysemous surface words or tokens as memory hubs—and wasting high-dimensional context windows disambiguating whether “apple” means the fruit or an iPhone—every distinct unit of meaning receives its own unique **Hash Node** in the shallowest pre-linguistic layer.
  - Learning a new concept simply allocates a new Hash ID; complex meanings form by combining simpler nodes.
  - The immediately adjacent layer stores **explicit edges** with multi-hormone scores and **no dense black-box weight matrices**: learning new experience or knowledge draws a new edge between nodes, and an utterance (such as “I drink wine”) activates only a handful of core nodes without combinatorial storage explosion.
- **Beyond fixed predefined sememes: a four-level dynamic fission / fusion ladder (`P1–P4`)**
  - “Atomic meanings” are not a human-curated dictionary frozen in advance; they evolve from coarse holistic impressions toward fine causal logic through contrastive fission and recombination:
  - **P1 Unanalyzed holophrase chunk**: an infant hit while hearing “You must not do that” cannot parse grammar or salience, storing the entire raw stimulus as one coarse Hash Node bound directly to high pain for survival;
  - **P2 Contrastive fission**: encountering a contrasting episode (e.g., being hugged while hearing “You are so good” with a dopamine reward) lets the system compare episodes and split the coarse node downward into `#you` and `#must-not-do-that`;
  - **P3 Relational slots and recombination**: agent, action, and negation structure emerge, enabling productive cross-context recombination;
  - **P4 Sedimented causal meta-logic**: abstract causal regularities settle at the riverbed, remaining splittable upon counterexamples or packable upward into macro-nodes for speed.
- **Birth-context memory slices (`.dSYM` auditability) and `GPU × CPU × Disk` hardware isomorphism**
  - Before genuine mastery is verified, assigning a one-line text gloss to a hash would fake understanding; instead, each hash links out-of-band to its **original episode and birth-context memory slice**, preserving lossless raw material for later fission while acting like a compiler's offline `.dSYM` debug symbol table.
  - This maps cleanly onto three hardware tiers—giving concrete engineering form to Chapter 2's metaphor of “a rational virtual machine running on an emotional host operating system”:
    1. **`GPU + VRAM` (Pre-linguistic fast intuitive pathfinding)**: holds only compact numeric Hash IDs and short hormone edge vectors—zero text in VRAM—scoring concurrent candidate chains in parallel;
    2. **`CPU + System RAM` (Post-linguistic slow attribution and graph-surgery workshop)**: caches birth-context memory slices of active hashes in large system RAM, where the branching-friendly CPU compares episodes, attributes causes, splits or merges hash nodes, and syncs updated pure topology back to `VRAM`;
    3. **`Disk` (Cold lifelong slice store and genealogy archive)**: stores every hash's birth snapshot and fission lineage at zero runtime VRAM cost, loaded into `RAM` for deep refactoring or queried offline to translate any numeric path trace into transparent human-readable history.

#### Narrative

In Section 5.4, I still described memories as connecting through shared “words / tokens.” I now treat their separation as an axiom: **surface words and pre-linguistic meanings must be completely decoupled.** Natural language overloads single words with unrelated senses (apple-the-fruit versus Apple-the-phone), forcing token-based models to burn massive context matrices on disambiguation. Assigning each distinct sense a dedicated Hash ID eliminates node-level polysemy at the root. Better still, we dispense with dense neural weight matrices altogether: the top pre-linguistic layer holds only Hash Nodes (allocating new hashes endlessly as new concepts appear), and the next layer holds explicit edges tagged with positive or negative hormone scores.

Yet asking how the very first nodes arise reveals why we cannot rely on a static, hand-authored list of “absolute semantic atoms.” When an infant is struck and hears “You must not do that!”, they have no idea which word carries primary weight; they bind the entire unanalyzed sound-and-situation chunk (**P1**) to pain. Only after contrasting episodes—such as being held warmly while hearing “You are so good!”—can the system split that coarse chunk (**P2**) into `#you` and `#must-not-do-that`, organize structural roles for free recombination (**P3**), and eventually deposit abstract causal meta-logic (**P4**).

This also resolves interpretability without bloating VRAM: before a concept is truly understood, a single-sentence dictionary definition is dishonest; what belongs behind a hash is the **raw birth-context memory slice** as understood at the time. That insight maps naturally onto modern heterogeneous hardware: **`GPU + VRAM`** keeps only numeric Hash IDs and hormone edge scores for ultra-fast parallel intuitive pathfinding with zero text overhead; **`CPU + System RAM`** caches active context slices to perform logical attribution and node fission/fusion surgery before pushing clean graph updates back to VRAM; and **`Disk`** archives the full genealogy like an offline `.dSYM` symbol file so humans can audit any numeric reasoning chain without paying a single megabyte of runtime VRAM. Remarkably, Chapter 2's personal metaphor—“a rational virtual machine (`CPU + RAM` attribution and refactoring) running on an emotional host system (`GPU + VRAM` hormone-weighted intuition)”—turns into a literal systems architecture.

> **【Scholarly note | Language acquisition, semantic primitives, and latent interpretability】Sememes, holophrase splitting, wake-sleep refactoring, and latent neuralese**
>
> Several threads in existing literature clarify what is shared and what differs in this design: (1) In lexical semantics, Zhendong Dong's *HowNet* (open-sourced by Tsinghua NLP as `OpenHowNet`) decomposes word senses using ~2,000 atomic *sememes*, whereas developmental psycholinguist Michael Tomasello's *Usage-Based Theory* shows empirically that infants begin with unanalyzed whole-utterance *holophrases* and derive slots and constructions via contrastive *chunk-splitting*—closely paralleling the `P1→P4` fission trajectory over a static sememe list. (2) In library learning, Ellis et al.'s `DreamCoder` (2021) alternates wake-phase problem solving with sleep-phase abstraction that refactors stored traces into reusable primitives. (3) In token-free reasoning and interpretability, Meta's `Large Concept Models (LCM)` (2024) and continuous latent reasoning `Coconut` (2024) operate above surface tokens in continuous vector spaces, which can drift into opaque internal “neuralese,” while Anthropic's Sparse Autoencoders (`SAE`, 2024) recover monosemantic features post hoc at significant training and runtime VRAM cost. Keeping numeric hash topology in VRAM while archiving raw birth-context slices on Disk/RAM aims for native monosemantic traceability at zero runtime VRAM overhead, pending prototype validation. [OpenHowNet](https://github.com/thunlp/OpenHowNet) · [DreamCoder](https://arxiv.org/abs/2006.08381) · [Meta LCM](https://arxiv.org/abs/2412.08821) · [Coconut](https://arxiv.org/abs/2412.06769) · [Anthropic SAE](https://transformer-circuits.pub/2024/scaling-monosemanticity/)

![Figure 11. Dynamic meaning-fission ladder and three-tier hardware mapping](../../assets/figures/en/11_fission_pyramid_and_hardware_tiers.svg)

**【Author's hypothesis / Conceptual illustration】** Figure 11 pairs the four-level dynamic fission ladder from holistic chunks (`P1`) to causal meta-logic (`P4`) on the left with the `GPU/VRAM`, `CPU/RAM`, and `Disk` cognitive-storage hierarchy on the right. [Editable source](../../assets/figures/en/11_fission_pyramid_and_hardware_tiers.drawio)

### 6.4 The internalized sensor-butler, multi-hormone state table, and concurrent path scoring

**【Author's hypothesis】**

#### Key points

- **The internalized butler as a multi-hormone bodily sensor**
  - Rather than an external hardcoded rule interceptor, the “butler” is re-conceived as intrinsic sensory-affective machinery that translates tactile pain, reward, or emotional impact in conversation into multi-dimensional hormone values written to live state and memory edges.
- **State determinism: neither `Temperature` dice-rolling nor a rigid static lookup table**
  - Standard LLMs use a single static `Temperature` parameter and random seeds to mimic variety, substituting dice rolls for logical thought.
  - Eliminating random token sampling does not reduce the model to a frozen one-to-one lookup table: the system maintains a continuously flowing **multi-hormone state table** (e.g., dopamine, norepinephrine / pain-alertness, calmness, joy, sadness, anger). Given the exact hormone state at a moment, path selection follows deterministically from functional scoring, yet the hormone table itself shifts with every interaction—just as a person interprets a sad event differently when joyful versus grieving, or calm versus angry.
- **The “glowing red iron” example and concurrent pathfinding**
  - Imagine encountering a glowing red block of iron: initially attracted along `#red-glow → #cute-liking` (illustrative dopamine edge `+2`), touching it inflicts a burn, causing the pain sensor to write a high-alert edge `#glowing-iron → #severe-burn → #withdraw` (illustrative norepinephrine / pain score `+90`).
  - On the next encounter, concurrent spreading pathfinding evaluates all connected chains through a composite function combining edge scores (positive and negative) with the live hormone table; the `+90` avoidance chain decisively outweighs the `+2` curiosity chain and descends layer by layer into speech or motor withdrawal (retaining at most minimal phrase-affinity smoothing at the final surface verbalization step in an initial MVP).

#### Narrative

Translating Sections 4 and 5.3–5.5 (“base weight,” “base color,” and present-state modulation) into an executable engine led me to replace single-parameter `Temperature` sampling with **an internalized sensor-butler, a live multi-hormone table, and concurrent node pathfinding**. Earlier I assumed a butler had to police the model from outside; I realized that in human biology, the foundational butler *is* our sensory-hormonal apparatus—tactile pain, pleasure, and affective jolts writing chemical weights directly into experience.

A common misunderstanding in discussion is that removing probabilistic temperature must yield a rigid lookup table that repeats identical outputs forever. Not at all: human responses vary across moments not because neurons roll random seeds, but because **internal states flow**. Interpreting a sad remark while happy activates different associative channels than interpreting the same remark while sad or agitated. Replacing a dead scalar `Temperature` with a live **multi-hormone state table** makes every step state-deterministic in logic while keeping understanding dynamically alive.

The “glowing red iron” trace shows how fast this learns without dense backpropagation: an initial mild attraction to shiny red (`+2` dopamine) leads to a burn, and the pain sensor immediately records a `+90` norepinephrine/pain link on `#glowing-iron → #burn`. Next time, concurrent pathfinding fans out across all linked chains, evaluates the hormone scoring function, selects the winning chain, and progressively lowers it toward concrete words or action—updating behavior permanently from a single grounded episode.

> **【Scholarly note | Cognitive architectures and graph computation】Spreading activation, neuromodulation, and Graph Neural Networks (GNNs)**
>
> Propagating activation across concept links has classic roots in Collins and Loftus as well as Anderson's `ACT-R` cognitive architecture (*Spreading Activation*), while computational neuroscience models neuromodulators as global gating parameters—for example, Doya (2002) formalized how dopamine signals reward prediction error and plasticity whereas norepinephrine regulates arousal and attentional breadth. By contrast, although modern Graph Neural Networks (GNNs, e.g., Kipf & Welling, 2017) compute over nodes and edges, standard GNN layers still rely on learned dense weight matrices for message passing. Within this project's hypothesis, parameterized GNNs might serve as auxiliary surface unpackers, whereas the pre-linguistic core seeks explicit, weight-matrix-free path scoring over hormone-tagged edges. [ACT-R](http://act-r.psy.cmu.edu/) · [Doya, 2002](https://doi.org/10.1016/S0893-6080(02)00044-8) · [Kipf & Welling, 2017](https://arxiv.org/abs/1609.02907)

### 6.5 The U-shaped loop, embodied actions bound to meanings, and a 0/1 pyramid channel

**【Author's hypothesis / Cross-modal extension】**

#### Key points

- **Post-language as all physical-world surface signals in a U-shaped loop**
  - “Post-language” encompasses every surface signal exchanged with the physical world—written text, spoken audio, facial expressions, sensor streams, and bodily motion.
  - Both inputs and outputs live in this post-linguistic layer, connected by a U-shaped cycle: **post-linguistic physical input → upward unpacking into pre-linguistic meaning hashes and hormone shifts → concurrent graph pathfinding → downward descent back into speech or physical action**.
- **Embodied intelligence: binding actions directly to meaning nodes**
  - Because the core layer operates on language-agnostic meaning hashes rather than words, embodied robotics never needs to detour through text tokens—motor primitives and trajectories can bind directly to pre-linguistic meaning nodes under the same reward and pain feedback loop.
- **Connecting the “everything-as-signal-unit and `0/1` dynamic pyramid” hypothesis**
  - Studying attention and `KV Cache` also led me to a bottom-up signal unification hypothesis: audio need not be stripped of prosody via speech-to-text first, but can enter and exit directly as specialized frequency-band symbols alongside sensor and motor symbols; pushed to the digital limit where all signals reduce to `0` and `1`, a **multi-layer `0/1` dynamic pyramid** can condense frequent bit patterns into primary units and higher-level super-units (compressing routine intervals to save cache while zooming down to fine bit-level control on surprises), then expand super-units back to `0/1` outputs.
  - Such a `0/1` dynamic pyramid provides a natural candidate **ascending/descending signal elevator** on the two arms of the U-loop, while the explicit meaning-hash and hormone graph sits at the apex in place of a next-token probabilistic backbone.

#### Narrative

Once the pre-linguistic hash graph is in place, the rising-and-falling curve from Sections 5.6–5.8 becomes an explicit **U-shaped processing loop**. Everything available in reality—someone saying “you gained weight,” a frown, a camera frame, a motor pulse—belongs to the post-linguistic physical world. Signals must ascend by unpacking into meaning hashes and hormone impacts, traverse the pre-linguistic graph, and descend back into words or bodily action.

Embodied intelligence falls out naturally: rather than tethering robot motion to words, **actions bind directly to meaning nodes**. To bridge raw physical streams and high-level nodes, this loop connects directly with my companion hypothesis on native multimodal signals and binary hierarchies: instead of lossy text transcription, audio frequency-band symbols and sensorimotor pulses can be treated uniformly, and at the lowest level raw `0` and `1` streams can organize into a **hierarchical `0/1` pyramid**—combinations of `0/1` forming primary units, combinations of units forming higher super-units, and top-down expansion driving actuators back in `0/1`. Pairing a bottom-up/top-down `0/1` pyramid as the sensory-motor elevator with the explicit meaning-hash and hormone graph at its peak unifies perception, reasoning, and embodied action within one candidate blueprint.

> **【Scholarly note | Native multimodal and tokenizer-free hierarchies】Frequency-domain tokens and dynamic byte pyramids**
>
> Recent work explores both text-free native signal units and tokenizer-free hierarchies: (1) Kyutai's full-duplex speech model `Moshi` (2024) streams neural audio codec tokens directly alongside text to preserve paralinguistic tone, while Physical Intelligence's `FAST` (2025) applies the Discrete Cosine Transform (DCT) to compress high-frequency continuous robot trajectories into frequency-domain action tokens. (2) At the byte level, `bGPT` (2024) models binary data directly, and Meta's `Byte Latent Transformer (BLT)` (2024) together with Hwang et al.'s `H-Net` (2025) replace fixed tokenizers with entropy-driven or end-to-end dynamic chunking hierarchies over raw bytes. Existing systems retain dense probabilistic backbones; coupling a dynamic byte/frequency pyramid as the I/O codec beneath an explicit meaning-hash graph is a cross-paradigm synthesis proposed here for future testing. [Moshi](https://arxiv.org/abs/2410.00037) · [FAST](https://arxiv.org/abs/2501.09747) · [bGPT](https://arxiv.org/abs/2402.19155) · [Meta BLT](https://arxiv.org/abs/2412.09871) · [H-Net](https://arxiv.org/abs/2507.07955)

### 6.6 Zero-meaning infant cold start and subtracting from human cognition into AI

**【Philosophical position / Author's hypothesis】**

#### Key points

- **Challenging the pretraining dogma: a zero-meaning infant cold start**
  - It is easy to assume a model must ingest trillions of words in pretraining to acquire meta-cognition before doing anything useful—yet human infants are born without any pretrained text corpus.
  - Under this hypothesis, a system can boot in a **`0`-meaning-node** state: possessing zero pretrained weights and only innate `foundation` hormone sensors plus contrastive fission rules, defining its very first meaning hashes and edges bottom-up from environmental and social feedback.
- **Why affective interpretive bias is a feature: building genuine thought before benchmark tools**
  - With a multi-hormone table, anger or sadness will skew how an input is interpreted. Rather than a bug, this mirrors genuine human understanding—different baseline hormone sensitivities naturally express distinct personalities.
  - Instead of chasing a “smarter benchmark-solving black box,” I want to simulate transparent, human-like listening and thought across the full human hormone range first; for an initial text MVP, an **empathic companion (an AI girlfriend / companion dialogue prototype)** offers the sharpest testbed because genuine emotional alignment versus shallow token-stitching is immediately felt.
- **“AI is not built by adding onto humans, but by subtracting from humans”**
  - Once transparent human-like cognition works across the full hormone spectrum, creating a calm, reliable task-oriented AI agent requires no separate black-box stack.
  - We simply **subtract** on top of human cognition—attenuating or zeroing out specific hormone dimensions such as anger, tilt, or emotional rumination—turning the exact same meaning graph into an ultra-calm task agent.

#### Narrative

When asked how to prevent an end-to-end text system from learning the same opaque shortcuts as conventional LLMs during pretraining, my answer is simple: **why assume massive pretraining is mandatory at all?** Returning to the “infant” starting point in Section 5.9, a newborn begins with **zero meaning nodes**—no pretrained corpus, only innate `foundation` sensors for hunger, pain, and comfort. Through real feedback, attribution, node creation, and chunk fission, conceptual structure can grow bottom-up from zero.

Likewise, when challenged that hormone modulation will cause biased interpretations when “angry” or “upset,” I ask: **why shouldn't it?** My goal in Anyone's Intelligence has never been to engineer a cleverer exam-taking black box, but to uncover transparent, human-like thinking and listening. Variations in hormone thresholds define distinct personalities, and affective shifts are part of how humans actually understand one another—which is why my preferred first language MVP is an **empathic AI companion / AI girlfriend prototype**, where deep attunement to subtext and mood matters most.

That leads directly to a guiding principle: **AI is not constructed by piling mechanisms above human cognition; AI is obtained by subtracting from human cognition.** You do not need an assistant to lose its temper while executing a workflow—but once genuine, non-black-box human thinking is working with a full hormone table, dialing down or deleting specific hormone weights like anger or agitation immediately yields a composed, focused task-oriented agent from the very same cognitive core.

> **【Scholarly note | Zero-pretraining cognition and affective decision theory】Experience-grounded reasoning (NARS) and somatic markers**
>
> Two established research traditions provide useful counterpoints: (1) Pei Wang's Non-Axiomatic Reasoning System (`NARS` / `OpenNARS`) formalizes general intelligence under the *Assumption of Insufficient Knowledge and Resources (AIKR)*, explicitly rejecting static web-scale pretraining in favor of booting with an empty concept network that grows strictly from real-time experiential feedback. (2) Neuroscientist Antonio Damasio's *Somatic Marker Hypothesis* argues that bodily and emotional state markers are not irrational noise but indispensable heuristics enabling humans to prune decision trees and navigate social empathy. Extending these ideas into a dual-mode system—first validating full-spectrum affective empathy and then ablating selected hormone dimensions into a calm task agent—constitutes a falsifiable engineering hypothesis unique to this project. [OpenNARS](https://github.com/opennars/OpenNARS-for-Applications) · [NARS overview](https://cis.temple.edu/~pwang/NARS-Intro.html)

![Figure 12. Hormone-modulated pathfinding and subtraction from human to AI](../../assets/figures/en/12_hormone_pathfinding_and_subtraction.svg)

**【Author's hypothesis / Conceptual illustration】** Figure 12 illustrates internalized sensor-written hormone edges and concurrent path scoring with the “glowing red iron” example (top), followed by the three-stage progression from a zero-meaning infant start through full-hormone empathic cognition to hormone-subtracted task AI (bottom). [Editable source](../../assets/figures/en/12_hormone_pathfinding_and_subtraction.drawio)

### 6.7 Candidate minimal prototypes and open engineering challenges

**【Open questions / Prototype roadmap】**

#### Key points

- **Two complementary offline minimal viable prototype (MVP) tracks**
  - **Track A (Language empathy and hormone-subtraction toggle)**: within a bounded offline dialogue domain, use a lightweight surface unpacker to map utterances into meaning hashes and hormone impacts, testing multi-hormone path scoring, offline `.dSYM` context-slice auditing, and one-switch ablation between full-hormone companion mode and emotion-zeroed task mode.
  - **Track B (Zero-meaning infant cold-start sandbox)**: initialize `0` meaning nodes with only pain and reward sensors (simulating glowing red iron and contrastive praise/reprimand holophrases) to test autonomous `P1→P4` fission and resilience against injected minor edge errors via feedback scouring.
- **Primary unresolved engineering bottlenecks**
  - **Black-box-free upward unpacking**: because all real inputs and texts live in the post-linguistic layer, reliably unpacking complex natural language into meaning hashes and hormone deltas without leaning on a conventional black-box LLM remains the hardest step in the U-loop.
  - **Mathematical stability of multi-hormone scoring**: specifying decay rates, multiplicative vs. additive coupling, and homeostatic bounds so extreme hormone spikes do not permanently lock path selection.
- **Current status and safety alignment**
  - Every mechanism in Chapter 6 remains a conceptual design awaiting implementation; future experiments follow the controlled ablation rules in the [early research plan](../RESEARCH_PLAN.md) and the offline isolation requirements in the [safety documentation](../SAFETY.md).

#### Narrative

With Chapter 6, the abstract cognitive chain from November and the December weightless-graph architecture lock together across representation, hardware, and developmental philosophy: `VRAM` scores numeric hash paths under live hormones, `CPU + RAM` refactors coarse chunks using stored birth-context slices, and `Disk` preserves a lifelong `.dSYM` genealogy for transparent offline auditing. Next steps can stay small and offline—either a micro-sandbox testing zero-meaning infant fission on glowing-iron and holophrase contrasts, or a bounded dialogue prototype testing whether subtracting specific hormone dimensions cleanly shifts an empathic companion graph into a calm task agent.

At the same time, the hardest bottleneck sits squarely in plain sight: all human training material and conversation arrive as post-linguistic surface signals, so bridging complex natural language upward into pure meaning hashes and hormone scores—without smuggling a conventional black-box pretrained model back into the core—remains an open problem alongside formalizing homeostatic multi-hormone math. Recording both the unified architecture and its sharpest unsolved hurdles is how I want Anyone's Intelligence to grow in public.
