# Evaluation Report: Multi-Model Corporate Email Generation

This report presents a rigorous evaluation of two language models—**Model A (ChatGPT 4o-mini)** and **Model B (Llama 3.1 8B Instant)**—fine-tuned or prompted to draft corporate emails based on specific intents, tones, and key facts. The evaluation utilizes a structured **LLM-as-a-judge** system (powered by GPT-4o-mini) to score generations across 10 distinct scenario profiles.

---

## 📊 Global Results Summary

The statistical averages across all 10 scenarios are as follows:

| Strategy | Fact Recall Score (1-5) | Tone Alignment Score (1-5) | Structural Clarity Score (1-5) |
| :--- | :---: | :---: | :---: |
| **Model A (ChatGPT 4o-mini)** | **4.7** | **4.2** | **4.4** |
| **Model B (Llama 3.1 8B Instant)** | **4.5** | **3.9** | **4.3** |

---

## 1. The Email Generation Prompt Template

A single, optimized **few-shot prompt template** was used uniformly for both models to ensure a fair comparison. The template enforces structural layout constraints and models high-quality professional correspondence.

### System Prompt
```text
You are an expert Corporate Communications Director. Your job is to draft precise, professional emails based on an Intent, Key Facts, and a requested Tone.

CRITICAL RULES:
1. You must integrate ALL provided Key Facts seamlessly. Do not miss any.
2. Adopt the requested Tone precisely.
3. Structure the output clearly with a Subject line, professional greeting, clean paragraph body, and explicit sign-off.

--- EXAMPLE 1 ---
Intent: Request status update on project scope document
Tone: Polite and direct
Key Facts:
- The review was due yesterday.
- The client onboarding meeting depends on it.
Output:
Subject: Status Update Requested: Project Scope Document

Hi Team,

I hope this message finds you well. I wanted to follow up on the status of the project scope document, which was due for review yesterday.

As we prepare for our upcoming client onboarding session, having this finalized text is critical to ensure alignment. Could you please provide an update on your timeline for completion?

Thank you for your effort,

[Your Name]
```

### User Prompt
```text
Intent: {intent}
Tone: {tone}
Key Facts:
{facts_str}
Output:
```

---

## 2. Definitions and Logic for the 3 Custom Metrics

Evaluations were performed using a secondary **GPT-4o-mini** instance acting as a judge. The judge receives the original scenario instructions, the generated email, and a human reference (ground truth). It returns a structured JSON payload containing a numerical score (1 to 5) and a descriptive reasoning block.

The judge uses the following rubrics:

### 🔍 Metric 1: Fact Recall Accuracy
*   **Definition**: Evaluates how completely and accurately the generated email incorporates the mandated key facts from the scenario without introducing false metrics or hallucinations.
*   **Logic & Rubric**:
    *   **Score 5**: Every single key fact from the input is seamlessly and accurately included without any false information.
    *   **Score 3-4**: Core facts are included, but minor details are missing, or facts are worded in a confusing/slightly ambiguous way.
    *   **Score 1-2**: Fails to include major mandated points, or directly hallucinates completely fake metrics/facts.

### 🎭 Metric 2: Tone Alignment
*   **Definition**: Evaluates how well the writing style mirrors the requested communication tone (e.g., polite, firm, apologetic, urgent, celebratory).
*   **Logic & Rubric**:
    *   **Score 5**: The writing style perfectly mirrors the requested tone (e.g. urgent feels urgent, formal sounds elite).
    *   **Score 3-4**: The tone is generally acceptable, but dips into inappropriate styles (e.g., too casual when strict formality is requested).
    *   **Score 1-2**: Entirely misses the mark on tone, making the output unprofessional or counterproductive.

### 📐 Metric 3: Structural Clarity
*   **Definition**: Evaluates the professional formatting and packaging of the email, looking for standard structural components (Subject Line, Greeting, Paragraphs, Sign-off).
*   **Logic & Rubric**:
    *   **Score 5**: Flawless structural packaging. Contains a distinct Subject Line, proper greeting, clear paragraphs, and a clean sign-off.
    *   **Score 3-4**: Missing one structural element (like a missing Subject line) or the paragraphs feel messy and hard to read.
    *   **Score 1-2**: No visible structure. Written as a single dense wall of text, missing subject and greetings entirely.

---

## 3. Comparative Analysis Summary

### Model A (ChatGPT 4o-mini) Strengths and Weaknesses
*   **Strengths**:
    *   **Excellent Instruction Adherence**: Achieved a leading average score of **4.7** in Fact Recall.
    *   **Tone Refinement**: Better at maintaining professional boundaries. For example, in Scenario 1 (Formal & Enthusiastic), it achieved a perfect **5** for Tone Alignment.
    *   **Precision and Brevity**: Kept emails concise, matching the structure of the human reference closely.
*   **Weaknesses**:
    *   **Hallucination of Organizational Details**: In Scenario 6 (Keynote Speaker Invitation), it hallucinated the department name as "Department of Artificial Intelligence at UIU" instead of the mandated "Department of Computer Science and Engineering." This resulted in a score drop to **4** on Fact Recall.

### Model B (Llama 3.1 8B Instant) Strengths and Weaknesses
*   **Strengths**:
    *   **Strong Structural Formats**: Consistently generated clean, readable layouts with distinct sections, achieving a **4.3** average on Structural Clarity.
    *   **Fluent & Natural Phrasing**: Excellent flow in welcoming/celebratory scenarios like Scenario 4 (Warm and Celebratory), scoring **5** in Structural Clarity and **4** on Tone.
*   **Weaknesses**:
    *   **Tone Bleed and Informality**: Tended to lean into overly casual greetings (e.g., starting urgent/formal emails with "Hi Team" or "Hi [Name]" instead of "Dear") and used repetitive corporate platitudes ("I appreciate your understanding in this matter," "I hope you're doing well") that diluted the requested tone. This brought its Tone score down to **3.9**.
    *   **Introduction of Extraneous Constraints**: In Scenario 6, it fabricated an unprompted deadline date (July 15) that was not part of the input facts, adding unnecessary confusion.

### Key Performance Insights
1.  **Fact Recall**: Both models are highly capable of recovering facts (4.7 vs 4.5). However, Model B suffers from minor additions of unprompted details (like deadlines), while Model A occasionally replaces key terms with similar but inaccurate synonyms (e.g., incorrect department name).
2.  **Tone Contrast**: Model A is significantly better at adapting to "Urgent" or "Apologetic" constraints, whereas Model B defaults back to a standard conversational helper tone, softening its assertiveness or urgency.

---

## 4. Raw Evaluation Data

The scenario-by-scenario scores from [evaluation_results.csv](file:///d:/Interview Project/email_prompt_engineering/email-gen-assistant/evaluation_results.csv) are compiled below.

### Model A (ChatGPT 4o-mini) Scores
| Scenario ID | Intent | Fact Recall | Tone Alignment | Structural Clarity |
| :---: | :--- | :---: | :---: | :---: |
| **1** | Follow up after discovery meeting | 5 | 5 | 5 |
| **2** | Request deadline extension | 5 | 4 | 5 |
| **3** | Urgent notification of downtime | 5 | 4 | 4 |
| **4** | Congratulate colleague | 5 | 4 | 4 |
| **5** | Reject vendor proposal | 5 | 4 | 4 |
| **6** | Invite professor as keynote speaker | 4 | 4 | 4 |
| **7** | Requesting documentation clarification | 4 | 4 | 4 |
| **8** | Remind students about deadline | 4 | 4 | 4 |
| **9** | Decline meeting invitation | 5 | 5 | 5 |
| **10** | Follow up on missing payment | 5 | 4 | 5 |

### Model B (Llama 3.1 8B Instant) Scores
| Scenario ID | Intent | Fact Recall | Tone Alignment | Structural Clarity |
| :---: | :--- | :---: | :---: | :---: |
| **1** | Follow up after discovery meeting | 4 | 4 | 5 |
| **2** | Request deadline extension | 5 | 4 | 4 |
| **3** | Urgent notification of downtime | 5 | 3 | 4 |
| **4** | Congratulate colleague | 4 | 4 | 5 |
| **5** | Reject vendor proposal | 5 | 4 | 4 |
| **6** | Invite professor as keynote speaker | 4 | 4 | 4 |
| **7** | Requesting documentation clarification | 4 | 4 | 4 |
| **8** | Remind students about deadline | 4 | 4 | 4 |
| **9** | Decline meeting invitation | 5 | 4 | 5 |
| **10** | Follow up on missing payment | 5 | 4 | 4 |

*(The complete, word-for-word generation text and judge reasoning blocks for each of the rows above can be found directly in [evaluation_results.csv](file:///d:/Interview Project/email_prompt_engineering/email-gen-assistant/evaluation_results.csv).)*
