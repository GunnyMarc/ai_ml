# AI/ML Projects Repository

A collection of AI, Machine Learning, and NLP projects spanning RAG systems, AI agents, web scraping, computer vision, and more. Each subdirectory is a self-contained project or learning module.

---

## Directory Overview

### [ABI](./ABI)
**Application Adoption Barrier Analyzer**

A Streamlit application for analyzing adoption barriers from uploaded data and PDFs. Uses OpenAI for analysis, with data visualization via matplotlib, seaborn, and plotly.

**Key Technologies:** Streamlit, OpenAI API, PyPDF2, pandas, matplotlib, plotly
**Usage:** `streamlit run app_adopt_barrier.py`

---

### [AI_Bootcamp](./AI_Bootcamp)
**CX Delivered AI/ML Training Materials**

Six Jupyter notebook demos covering a full AI/ML curriculum:
- **Demo1** - ML tools and full project pipeline (scikit-learn, ensemble methods)
- **Demo2** - CUDA speed testing and GPU acceleration
- **Demo3** - TensorFlow vs PyTorch comparison
- **Demo4** - Computer Vision with CNNs
- **Demo5** - Self-Attention mechanism walkthrough
- **Demo6** - LLAMA Nemo GuardRails

Also includes SLURM job submission configs, Kubernetes setup notes, and sample datasets (`Labels.csv`, `Loan_Modelling.csv`, `ecomm.db`).

**Key Technologies:** TensorFlow, PyTorch, CUDA, LLAMA, Nemo GuardRails, SLURM, Kubernetes

#### [AI_Bootcamp/BootCamp_Helper](./AI_Bootcamp/BootCamp_Helper)
**RAG-based Knowledge Assistant for Bootcamp Content**

An advanced RAG system using LangGraph workflow orchestration with quality scoring (groundedness and precision checks). Ingests bootcamp presentation materials into ChromaDB with semantic chunking, then answers questions with multi-stage retrieval and quality control loops.

**Key Technologies:** Azure OpenAI (GPT-4o), ChromaDB, LangGraph, sentence-transformers, Streamlit
**Usage:** `bash run_app.sh` or `streamlit run app.py`

---

### [claude-mcp-test](./claude-mcp-test)
**Claude MCP Integration Demo**

Demonstrates Claude Desktop integration with Model Context Protocol (MCP) for automating GitHub workflows and Brave Search queries. Includes a sample HTML page and setup instructions for MCP server configuration.

**Key Technologies:** Claude MCP, GitHub API, Brave Search, Node.js

---

### [deeplearning](./deeplearning)
**Deep Learning Projects**

A collection of deep learning projects covering CNNs, transfer learning, and image classification. Each subdirectory is a self-contained project with notebooks, saved model weights, and supporting documentation.

#### [deeplearning/SVHN Digit Recognition](./deeplearning/SVHN%20Digit%20Recognition)
**Street View House Numbers Digit Classification**

Compares Artificial Neural Networks (ANNs) vs Convolutional Neural Networks (CNNs) on the SVHN dataset (42,000 train / 18,000 test, 32x32 grayscale, 10 digit classes). Builds four models across two pipelines: two ANNs (baseline 2-layer and deeper 5-layer with Dropout/BatchNorm) achieving ~78-82% accuracy, and two CNNs (2-layer baseline and 4-layer with BatchNorm/Dropout) achieving ~90% accuracy. Demonstrates that spatial-aware architectures significantly outperform flattened-input networks for image tasks.

**Key Technologies:** TensorFlow/Keras, NumPy, Matplotlib, Seaborn, scikit-learn
**Dataset:** SVHN subset (`.h5` format, 32x32 grayscale digits 0-9)

#### [deeplearning/facial_emotion_detection](./deeplearning/facial_emotion_detection)
**Facial Emotion Detection Capstone**

Classifies 48x48 facial images into four emotions (happy, sad, neutral, surprise) using six model architectures: three custom CNNs (Base, Complex, 5-Block) and three transfer learning models (VGG16, ResNet101, EfficientNetV2B2). Includes class weighting for imbalanced data, fine-tuning of EfficientNetV2B2, and TFLite quantization for edge deployment. The custom 5-Block CNN achieved best test accuracy at 84.38%. Designed for Google Colab execution.

**Key Technologies:** TensorFlow/Keras, EfficientNetV2B2, VGG16, ResNet101, TFLite, scikit-learn, Google Colab
**Dataset:** 15,109 train / 4,977 validation / 128 test images (48x48, grayscale + RGB)

---

### [deepSeekR1](./deepSeekR1)
**DeepSeek Model Integration Examples**

Multiple integration patterns for DeepSeek chat and reasoning models:
- Basic non-streaming and streaming usage
- Pydantic structured output validation
- LangChain integration
- Ollama local deployment

**Key Technologies:** DeepSeek API, LangChain, Pydantic, Ollama
**Usage:** `python deepseek_<variant>.py`

---

### [document-ragwGPT4-o-mini](./document-ragwGPT4-o-mini)
**Multi-User Document RAG System**

A full-featured document management and Q&A system using GPT-4o-mini. Supports multi-user workspaces, document sharing, PDF upload/processing, chat history, favorites, and light/dark themes. Uses FAISS for vector search with HuggingFace embeddings (all-MiniLM-L6-v2).

**Key Technologies:** OpenAI GPT-4o-mini, FAISS, HuggingFace embeddings, Streamlit, PDFMiner
**Usage:** `streamlit run app.py`

---

### [GL-AI_ML_Projects](./GL-AI_ML_Projects)
**Machine Learning Project Notebooks**

Six end-to-end ML project notebooks:
- FoodHub order analysis
- Decision trees and pruning
- Ensemble methods (Random Forest, Bagging, Boosting)
- Neural networks
- Convolutional Neural Networks (CNN)
- NLP text classification

**Key Technologies:** scikit-learn, pandas, numpy, TensorFlow, matplotlib

---

### [GL-NLP_Projects](./GL-NLP_Projects)
**Natural Language Processing Projects**

Four NLP-focused notebooks:
- Attention mechanism visualization
- NLP evaluation with ROUGE metrics
- Model fine-tuning workflows
- RAG implementation with CrewAI and Pydantic

Includes sample datasets for sentiment analysis and text classification.

**Key Technologies:** Transformers, BERT, ROUGE metrics, LangChain, CrewAI, Pydantic

---

### [LangChain](./LangChain)
**LangChain Agent Learning Resources**

Documentation and examples for LangChain agents using the React pattern, Python REPL tool integration, and DeepSeek API cost comparisons vs OpenAI.

**Key Technologies:** LangChain v0.3, Python REPL, DeepSeek API, LangSmith

---

### [langGraph](./langGraph)
**LangGraph Workflow Demonstrations**

Five Jupyter notebooks exploring LangGraph state management and multi-node workflows, including a travel chatbot with web search (DuckDuckGo), content extraction (Jina AI), and persistent memory (Mem0).

**Key Technologies:** LangGraph, LangChain, Mem0, DuckDuckGo Search, Jina AI
**Highlight:** Travel agent chatbot with memory retention and feedback loops

---

### [ollama](./ollama)
**Local LLM RAG with Ollama**

RAG system running entirely offline using Ollama for local LLM inference. Processes PDFs into ChromaDB and answers questions without any external API calls. Includes a custom Modelfile and Streamlit UI.

**Key Technologies:** Ollama, ChromaDB, LangChain, Streamlit
**Usage:** `streamlit run streamlit_app.py`

---

### [PydanticAI_Agents](./PydanticAI_Agents)
**Pydantic AI Agent Framework Examples**

Structured AI agent examples organized into subdirectories:

| Subdirectory | Description |
|---|---|
| `BasicUsage/` | Lessons 1-4: basic usage, conversations, dynamic prompts, tools |
| `dynamicSystemPrompts/` | 7 examples of static/dynamic system prompts and business coaching agents |
| `structuredData/` | Structured output examples: integers, capitals, invoices, resumes, real estate |
| `pydanticAgenticRagSuperbase/` | Agentic RAG with Supabase vector database and Streamlit UI |

**Key Technologies:** Pydantic AI, Supabase, Streamlit, OpenAI

---

### [pydanticRagWcrawl4AI_Supabase](./pydanticRagWcrawl4AI_Supabase)
**Web Crawling RAG with Pydantic AI and Supabase**

Combines Crawl4AI documentation scraping with Pydantic AI agents and Supabase vector embeddings. Crawls target documentation sites, stores embeddings in a self-hosted Supabase instance (Docker), and provides agentic Q&A with multiple tools.

**Key Technologies:** Crawl4AI, Pydantic AI, Supabase (Docker), OpenAI embeddings
**Usage:** `python crawl_pydantic_ai_docs.py` then `python rag_search.py`

---

### [RAG](./RAG)
**Core RAG Implementations with LangChain**

Seven Python scripts implementing RAG with multiple backends:
- BridgeIT authenticated enterprise RAG
- OpenAI-backed RAG
- PDF document processing variants
- Embedding management and vector store persistence

**Key Technologies:** LangChain, ChromaDB, HuggingFace embeddings, OpenAI, BridgeIT OAuth2

---

### [RAG_With_Crawl4AI](./RAG_With_Crawl4AI)
**Web Crawling RAG System**

RAG system with parallel web crawling using Crawl4AI and Playwright. Crawls documentation sites (single, sequential, or parallel mode), extracts markdown, stores in ChromaDB, and provides semantic search Q&A.

**Key Technologies:** Crawl4AI, ChromaDB, OpenAI GPT-4o, Playwright, Streamlit
**Usage:** Run a crawler script, then `streamlit run streamlit_app.py`

---

### [RAG_With_Crawl4AI_And_PDF](./RAG_With_Crawl4AI_And_PDF)
**Hybrid Web + PDF RAG System**

Extended RAG system supporting both web crawling and PDF document processing. Features a comprehensive Streamlit management UI with document statistics, batch operations, markdown export/import, conversation history, and PDF uploads up to 1GB.

**Key Technologies:** Crawl4AI, PyPDF2, ChromaDB, OpenAI GPT-4o, Streamlit
**Usage:** `streamlit run streamlit_app.py`

---

### [SolutionDomainsAnalyzer](./SolutionDomainsAnalyzer)
**Enterprise Solutions Domain Data Analyzer**

A Streamlit application for analyzing customer solution domain data from Excel files. Performs NLP-powered sentiment analysis (BART zero-shot), feature importance rating, duplicate detection (cosine similarity with SentenceTransformers), cross-domain analysis, and fuzzy LLM search. Supports both BridgeIT and OpenAI authentication.

**Key Technologies:** Streamlit, LangChain, BART (zero-shot), SentenceTransformers, BridgeIT, OpenAI
**Usage:** `streamlit run app_BIT.py` or `streamlit run app_OpenAI.py`

---

### [WebScraperWithGPT-4o](./WebScraperWithGPT-4o)
**Web Scraping with GPT-4o Summarization**

Scrapes web pages, summarizes content using GPT-4o, and converts to markdown or PDF. Includes a Streamlit interface for URL input and export.

**Key Technologies:** Streamlit, OpenAI GPT-4o, ReportLab, requests
**Usage:** `streamlit run app.py`

---

### [YouTube_Scraping](./YouTube_Scraping)
**YouTube Channel Data Extraction**

AgentQL and Playwright-based YouTube channel scraper that extracts video data and generates AI-powered summaries using Grok (xAI). Outputs structured JSON.

**Key Technologies:** AgentQL, Playwright, Grok (xAI)
**Usage:** `python main-agent.py`

---

### [youtube-shorts-analyzer](./youtube-shorts-analyzer)
**YouTube Shorts and Video Analyzer**

Comprehensive YouTube channel analyzer with a Streamlit web interface. Differentiates between Shorts and regular videos, displays results in a 3-column grid, and tracks views, duration, and publish dates.

**Key Technologies:** AgentQL, Playwright, Streamlit
**Usage:** `streamlit run streamlit_app.py`

---

## Common Patterns

| Pattern | Projects Using It |
|---|---|
| **RAG (Retrieval-Augmented Generation)** | AI_Bootcamp/BootCamp_Helper, document-ragwGPT4-o-mini, ollama, PydanticAI_Agents, pydanticRagWcrawl4AI_Supabase, RAG, RAG_With_Crawl4AI, RAG_With_Crawl4AI_And_PDF |
| **Deep Learning / CNNs** | AI_Bootcamp (Demo4), GL-AI_ML_Projects (CNN notebook), deeplearning/SVHN Digit Recognition, deeplearning/facial_emotion_detection |
| **Transfer Learning** | deeplearning/facial_emotion_detection (VGG16, ResNet101, EfficientNetV2B2) |
| **Streamlit UI** | ABI, AI_Bootcamp/BootCamp_Helper, document-ragwGPT4-o-mini, ollama, RAG_With_Crawl4AI, RAG_With_Crawl4AI_And_PDF, SolutionDomainsAnalyzer, WebScraperWithGPT-4o, youtube-shorts-analyzer |
| **ChromaDB Vector Store** | AI_Bootcamp/BootCamp_Helper, ollama, RAG, RAG_With_Crawl4AI, RAG_With_Crawl4AI_And_PDF |
| **Web Crawling** | RAG_With_Crawl4AI, RAG_With_Crawl4AI_And_PDF, pydanticRagWcrawl4AI_Supabase, WebScraperWithGPT-4o, YouTube_Scraping, youtube-shorts-analyzer |
| **LangChain/LangGraph** | AI_Bootcamp/BootCamp_Helper, LangChain, langGraph, RAG, RAG_With_Crawl4AI, SolutionDomainsAnalyzer |

## License

See [LICENSE](./LICENSE) for details.
