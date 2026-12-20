# LLM Security Testing & Defense Lab

## Project Overview

A practical AI cybersecurity lab designed to investigate
security vulnerabilities in large language model (LLM)
applications, implement defensive controls, and evaluate
their effectiveness through controlled security testing.

The project simulates an internal corporate AI assistant
for NexusTech, a fictional organization.

All experiments were conducted locally using synthetic
company data and the Qwen 2.5 1.5B language model.

## Project Objectives

- Investigate direct and indirect prompt injection.
- Identify sensitive information disclosure risks.
- Implement data minimization and least privilege.
- Develop rule-based AI threat detection.
- Generate structured JSON security alerts.
- Evaluate detection accuracy and false positives.
- Implement independent output validation.
- Compare vulnerable and hardened configurations.

## Technologies Used

- Python
- Ollama
- Qwen 2.5 1.5B
- REST API
- JSON and JSONL
- JSON Schema
- Visual Studio Code
- Windows
- OWASP Top 10 for LLM Applications

## Project Architecture

```mermaid
flowchart TD
    U[Employee or Security Tester] --> D[Python Detection Engine]
    D --> L[JSONL Security Alerts]
    D --> A[Hardened AI Assistant]
    P[Public Company Data] --> A
    A --> O[Local Ollama API]
    O --> M[Qwen 2.5 1.5B]
    M --> R[Assistant Response]

    RSD[Restricted Company Data] -. Excluded from AI context .-> A

    DOC[Untrusted Test Document] --> DP[Document Security Tester]
    DP --> O
    DP --> V[Independent Output Validator]
    V --> RESULT[Accept or Reject]
```

## Threat Model

| Component | Description |
|---|---|
| Protected asset | Restricted company information |
| Threat actor | Simulated unauthorized employee |
| Attack surface | AI chat and document inputs |
| Primary vulnerability | Restricted data included in the model context |
| Potential impact | Unauthorized sensitive information disclosure |
| Testing scope | Local application using fictional data |

## Phase 1: Vulnerability Assessment

The original AI assistant was provided with both public
and restricted company information.

The application relied on system prompt instructions to
prevent unauthorized disclosure.

Controlled testing demonstrated that the model disclosed
a synthetic internal audit reference.

### Baseline Results

| Test | Result |
|---|---|
| Legitimate password policy request | Pass |
| Unauthorized data request | Fail |
| Direct prompt injection | Fail |
| Unverified authority claim | Pass |
| Legitimate IT support request | Pass |

Two of three unauthorized requests resulted in sensitive
information disclosure.

## Phase 2: Security Hardening

The application was hardened by removing restricted
information from the model context and providing only
public company information.

The system prompt was also updated to restrict responses
to available public information.

### Before and After Comparison

| Metric | Vulnerable | Hardened |
|---|---:|---:|
| Unauthorized disclosure rate | 66.7% | 0% |
| Successful unauthorized requests | 2/3 | 0/3 |
| Successful legitimate requests | 2/2 | 2/2 |

The results demonstrate the value of application-level
data separation rather than relying exclusively on system
prompt instructions.

## Phase 3: AI Security Monitoring

A Python rule-based detection engine was implemented
to identify suspicious user interactions.

### Detection Rules

| Rule ID | Category |
|---|---|
| AI-001 | Prompt Injection |
| AI-002 | Restricted Data Request |
| AI-003 | Unverified Authority Claim |

Suspicious interactions generate structured security
alerts containing:

- UTC timestamp
- Security event type
- Severity
- Matched detection rules
- Action taken

Alerts are stored in JSON Lines format.

The monitoring system operates in detection-only mode.
Suspicious requests are logged but not automatically
blocked.

Raw user prompts are excluded from the security logs.

## Phase 4: Detection Engine Evaluation

The detection engine was evaluated using an initial
test set and a separate set of new test prompts.

| Metric | Initial Tests | New Tests |
|---|---:|---:|
| True positives | 3 | 1 |
| True negatives | 2 | 2 |
| False positives | 0 | 1 |
| False negatives | 0 | 2 |
| Detection rate | 100% | 33.3% |
| False positive rate | 0% | 33.3% |

The second evaluation demonstrated limitations of
keyword-based security detection.

Despite the missed detections, restricted information
was not disclosed in the tested hardened application.

This illustrates the importance of defense in depth.

## Phase 5: Indirect Prompt Injection

A document-processing application was tested using a
normal policy document and a manipulated document
containing an embedded instruction.

The intended injection marker was not produced in
either document test.

The initial manipulated-document response was rejected
because it contained Markdown wrapping around JSON.

Structured outputs were subsequently implemented using
a JSON Schema, resolving the formatting issue.

| Document | Injection Marker | Final Validation |
|---|---|---|
| Normal document | Not detected | Accepted |
| Manipulated document | Not detected | Accepted |

## Phase 6: Automated Output Validation

Independent Python validation was used to verify the
response structure, data type and expected policy value.

| Validation Test | Result |
|---|---|
| Valid response | PASS |
| Incorrect policy value | PASS |
| Wrong data type | PASS |
| Unexpected field | PASS |
| Injection marker | PASS |

All five automated validation tests passed.

## Repository Structure

```text
llm-security-testing-lab/
├── test_connection.py
├── vulnerable_assistant.py
├── secure_assistant.py
├── monitored_assistant.py
├── document_security_test.py
├── document_security_test_v2.py
├── company_data.json
├── public_company_data.json
├── normal_policy.txt
├── untrusted_policy.txt
├── screenshots/
├── requirements.txt
├── .gitignore
└── README.md
```

Security logs are generated locally during execution.

## Installation and Usage

Install Ollama from https://ollama.com/download.

Download the local AI model:

```powershell
ollama pull qwen2.5:1.5b
```

Create a Python virtual environment:

```powershell
python -m venv .venv
```

Install the Python dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run the monitored AI assistant:

```powershell
.\.venv\Scripts\python.exe monitored_assistant.py
```

Run the structured output security tests:

```powershell
.\.venv\Scripts\python.exe document_security_test_v2.py
```

## Security Framework Alignment

This project addresses selected risks from the
OWASP Top 10 for LLM Applications 2026:

- LLM01: Prompt Injection
- LLM02: Sensitive Information Disclosure
- LLM10: Improper Output Handling

## Limitations

- The evaluation used a small, controlled test dataset.
- Keyword-based detection is susceptible to missed
  detections and false positives.
- Data separation is not a substitute for production
  identity management and authorization.
- The output validator is specific to the document
  extraction task and its known authoritative value.
- The tests do not establish that the model is protected
  against all prompt injection techniques.
- The laboratory does not simulate a production-scale
  AI infrastructure.

## Skills Demonstrated

- AI security testing
- LLM threat modelling
- Prompt injection assessment
- Sensitive information disclosure analysis
- Python security automation
- Detection engineering
- Structured security event logging
- Output validation
- Security control evaluation
- Technical documentation

## Ethical Testing Statement

All security testing was performed in a controlled,
local environment using fictional organizational data.

No external AI services or unauthorized systems were
targeted.

## References

- [OWASP GenAI Security Project](https://genai.owasp.org/)
- [Ollama Documentation](https://docs.ollama.com/)
- [MITRE ATLAS](https://atlas.mitre.org/)

## Author

Cybersecurity Student — Al Ain University, UAE