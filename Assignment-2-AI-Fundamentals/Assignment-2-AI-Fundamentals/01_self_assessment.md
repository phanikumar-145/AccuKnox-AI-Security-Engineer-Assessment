# 1. Self-assessment

**Scale:** A — strong understanding; B — intermediate understanding; C — beginner understanding. These are suggested ratings based only on the background provided, not verified test results. Adjust them to match what you can explain and demonstrate independently. Practical experience with tools does not automatically imply expertise in model training or production operations.

## 1. Large Language Models (LLMs) — B

- **Suggested understanding:** Practical familiarity with building LLM applications using tools such as LangChain, Groq API, embeddings and retrieval-augmented generation (RAG). Understand that an LLM generates text from a prompt and can make mistakes.
- **Concepts to know:** Tokens and context windows; prompt design; temperature; hallucinations; embeddings and retrieval; RAG versus fine-tuning; latency, privacy and prompt injection.
- **Example:** For a question about a company's leave policy, retrieve relevant policy passages using embeddings, add the passages to the prompt, and ask the model to answer with references. Check the retrieved passages if the answer looks wrong.
- **Possible interview questions:**
  - **Q: What is RAG?** A: Retrieving relevant external information and providing it as context to a model when it answers.
  - **Q: Does RAG guarantee a correct answer?** A: No. Retrieval may miss the right information, and the model may still misinterpret it.
  - **Q: What is a context window?** A: The maximum number of input and output tokens a model can handle together, subject to the provider's specific limits.

## 2. Deep Learning — C

- **Suggested understanding:** Basic knowledge of neural networks and their use for learning patterns; detailed architecture and training skills should not be assumed.
- **Concepts to know:** Layers, weights, activation functions, loss functions, backpropagation, gradient descent, overfitting, train/validation/test splits, and an introduction to transformers.
- **Example:** Describe how a small neural network might classify images: use labeled training images, update weights to reduce loss, then evaluate on unseen data.
- **Possible interview questions:**
  - **Q: What does backpropagation do?** A: It computes gradients of the loss with respect to model parameters so an optimizer can update them.
  - **Q: What is overfitting?** A: When a model fits training data too closely and performs poorly on new data.

## 3. Artificial Intelligence (AI) — B

- **Suggested understanding:** A data science graduate with basic ML knowledge and practical LLM applications can likely explain common AI use cases and limitations. This is not a claim of advanced knowledge across all AI subfields.
- **Concepts to know:** AI versus ML versus deep learning; prediction and generative tasks; evaluation; bias and fairness; privacy; human review; rule-based versus learned systems.
- **Example:** Explain that a support chatbot is an AI application that generates a response, while a fixed rule such as `if balance < 0: alert` alone does not learn from data.
- **Possible interview questions:**
  - **Q: How are AI and ML related?** A: ML is a subset of AI in which systems learn patterns from data.
  - **Q: What is a risk of an AI assistant?** A: It can produce a confident but incorrect answer, so important decisions need verification.

## 4. Machine Learning (ML) — B

- **Suggested understanding:** Basic ML concepts from data science studies, such as using examples to train and evaluate predictive models. Intermediate is a suggested starting point; choose C if you cannot yet apply these ideas independently.
- **Concepts to know:** Supervised and unsupervised learning; features and labels; train/validation/test splits; data leakage; overfitting; precision, recall and appropriate evaluation metrics.
- **Example:** Predict whether a customer will leave using historical features and labels. Split data before fitting preprocessing steps, compare models on validation data, and evaluate once on a held-out test set.
- **Possible interview questions:**
  - **Q: What is the difference between supervised and unsupervised learning?** A: Supervised learning uses target labels; unsupervised learning finds structure without target labels.
  - **Q: What is data leakage?** A: When information unavailable at prediction time improperly influences training or evaluation, producing misleading results.
  - **Q: Why use a test set?** A: To estimate performance on unseen data after model selection.
