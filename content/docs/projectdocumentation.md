# Multi-Agent Content Generation System
## Project Documentation

---

## Problem Statement

The task is to design and implement a production-grade, modular multi-agent system that automatically generates structured, machine-readable content pages from a small product dataset. The system must:

1. Parse raw product data into a clean internal model
2. Automatically generate at least 15 categorized user questions
3. Generate three distinct content pages: FAQ, Product Description, and Comparison
4. Output all content as clean, machine-readable JSON
5. Operate entirely through agent-based orchestration (not a monolithic script)

The system must demonstrate:
- Clear agent boundaries with single responsibilities
- Explicit orchestration flow (pipeline/DAG)
- Reusable content logic blocks
- Custom template engine
- Production-quality code architecture

**Key Constraint**: The system must use ONLY the provided product data. No external research or additional facts are permitted.

---

## Solution Overview

This system implements a **modular, multi-agent architecture** that transforms raw product data into three structured JSON content pages through a coordinated pipeline of specialized agents.

### Core Architecture Principles

1. **Agent-Based Design**: Each agent has a single, well-defined responsibility
2. **Pipeline Orchestration**: Sequential execution with clear data flow between agents
3. **Reusable Logic Blocks**: Content transformation functions that can be composed
4. **Template-Driven Output**: Structured templates define the final JSON schema
5. **No Global State**: All data flows explicitly through message passing

### System Components

- **Agents**: Specialized workers (Parser, Question Generator, Comparison)
- **Logic Blocks**: Reusable content transformation functions
- **Templates**: Output structure definitions
- **Orchestrator**: Pipeline coordinator

---

## Scope & Assumptions

### In Scope

- Multi-agent system design and implementation
- Content generation for FAQ, Product Description, and Comparison pages
- JSON output generation
- Modular, extensible architecture
- System documentation

### Out of Scope

- External API calls or LLM integration (pure rule-based logic)
- UI/website development
- Database persistence
- User authentication or authorization
- Real-time updates or streaming

### Assumptions

1. Input data is always in the specified JSON format
2. All required fields are present in input data
3. Product B (for comparison) is fictional but realistic
4. Output JSON files are written to local filesystem
5. Python 3.7+ environment available
6. No external dependencies beyond standard library

---

## System Design

### Architecture Overview

The system follows a **pipeline-based orchestration pattern** with clear separation of concerns:

```
Raw Product Data
    ↓
[Product Parser Agent] → Parsed Product Model
    ↓
    ├─→ [Logic Blocks] → Content Blocks
    ├─→ [Question Generator Agent] → Categorized Questions
    └─→ [Comparison Agent] → Comparison Data
    ↓
[Templates] → Structured JSON Pages
    ↓
Output Files (faq.json, product_page.json, comparison_page.json)
```

### Agent Responsibilities

#### 1. Product Parser Agent (`ProductParserAgent`)
- **Responsibility**: Parse and validate raw product data into clean internal model
- **Input**: Raw product data dictionary
- **Output**: Normalized, validated product model
- **Key Operations**:
  - Field validation
  - Data normalization (lists, strings)
  - Metadata extraction

#### 2. Question Generation Agent (`QuestionGenerationAgent`)
- **Responsibility**: Generate categorized user questions from product data
- **Input**: Parsed product model
- **Output**: 15+ categorized questions with answers
- **Categories**: Informational, Safety, Usage, Purchase, Comparison, Ingredients
- **Key Operations**:
  - Template-based question generation
  - Category assignment
  - Answer generation from product data

#### 3. Comparison Agent (`ComparisonAgent`)
- **Responsibility**: Create fictional Product B and generate comparison data
- **Input**: Parsed product model (Product A)
- **Output**: Structured comparison between Product A and Product B
- **Key Operations**:
  - Fictional product generation
  - Multi-dimensional comparison (price, concentration, ingredients, benefits, skin types, usage)
  - Winner determination by category
  - Recommendation generation

### Content Logic Blocks

Logic blocks are **pure transformation functions** that convert structured data into structured content fields. Each block is independent and reusable.

#### Available Blocks

1. **BenefitsBlock**: Transforms benefits list into structured benefits content
2. **UsageBlock**: Extracts and structures usage instructions (frequency, timing, amount, steps)
3. **SafetyBlock**: Generates safety information, precautions, and warnings
4. **PriceBlock**: Parses and formats pricing information
5. **IngredientsBlock**: Structures ingredients list with concentration data

**Design Pattern**: Each block inherits from `BaseContentBlock` and implements a `generate()` method that takes product data and returns structured content.

### Template Engine

Templates define the **structure and schema** of final output pages. Each template:

- Specifies required fields
- Defines dependencies on logic blocks
- Implements rendering logic
- Produces JSON-ready dictionaries

#### Templates

1. **FAQTemplate**: Renders FAQ page from questions data
   - Organizes questions by category
   - Includes metadata (total questions, categories, timestamp)

2. **ProductTemplate**: Renders product description page
   - Requires: benefits, usage, safety, price, ingredients blocks
   - Sections: Overview, Ingredients, Benefits, Usage, Safety, Pricing

3. **ComparisonTemplate**: Renders comparison page
   - Requires: Comparison data from ComparisonAgent
   - Includes: Comparison matrix, winners by category, recommendation

### Orchestration Flow

The `Orchestrator` class implements a **sequential pipeline** with the following execution steps:

```
Step 1: Parse Product Data
    ↓
Step 2: Generate Logic Blocks (parallelizable)
    ↓
Step 3: Generate Questions
    ↓
Step 4: Generate Comparison
    ↓
Step 5: Render Templates
    ↓
Step 6: Save Outputs
```

**Message Passing**: Each step receives explicit input data and produces explicit output data. No global state is maintained between steps.

**Execution State**: The orchestrator maintains an `execution_state` dictionary for debugging and inspection, but agents themselves are stateless.

### Data Flow

```
Input: Raw Product Data (dict)
    ↓
ProductParserAgent.execute()
    → Output: {"parsed_product": {...}, "status": "success"}
    ↓
Logic Blocks.generate(parsed_product)
    → Output: {"benefits_block": {...}, "usage_block": {...}, ...}
    ↓
QuestionGenerationAgent.execute({"parsed_product": ...})
    → Output: {"all_questions": [...], "total_count": 18, ...}
    ↓
ComparisonAgent.execute({"parsed_product": ...})
    → Output: {"comparison": {...}}
    ↓
Templates.render(product_data, logic_blocks, additional_data)
    → Output: Structured JSON dictionaries
    ↓
Save to files: faq.json, product_page.json, comparison_page.json
```

### Extensibility Points

The system is designed for easy extension:

1. **New Agents**: Inherit from `BaseAgent`, implement `execute()` method
2. **New Logic Blocks**: Inherit from `BaseContentBlock`, implement `generate()` method
3. **New Templates**: Inherit from `BaseTemplate`, implement `render()` method
4. **Pipeline Steps**: Add new steps to `Orchestrator.execute_pipeline()`

### Error Handling

- Input validation at agent boundaries
- Dependency checking in templates
- Clear error messages with context
- Graceful failure with informative exceptions

---

## Agent Responsibilities Summary

| Agent | Single Responsibility | Input | Output |
|-------|----------------------|-------|--------|
| ProductParserAgent | Parse & validate product data | Raw product dict | Parsed product model |
| QuestionGenerationAgent | Generate categorized questions | Parsed product | 15+ categorized Q&As |
| ComparisonAgent | Create comparison data | Parsed product | Comparison structure |
| Orchestrator | Coordinate pipeline execution | Raw product data | All generated pages |

---

## Orchestration Flow Explanation

The orchestration follows a **sequential pipeline pattern**:

1. **Initialization**: Orchestrator instantiates all agents, blocks, and templates
2. **Execution**: `execute_pipeline()` runs each step in order
3. **Data Passing**: Each step receives explicit input and produces explicit output
4. **State Management**: Orchestrator maintains execution state for debugging
5. **Output Generation**: Final step saves all pages as JSON files

**Why Sequential?**
- Logic blocks depend on parsed product data
- Questions depend on parsed product data
- Comparison depends on parsed product data
- Templates depend on logic blocks and agent outputs
- Clear dependency chain enables sequential execution

**Future Parallelization**: Steps 2-4 could be parallelized since they all depend only on parsed product data, not on each other.

---

## File Structure

```
kasparro-ai-agentic-content-generation-system/
│
├── agents/
│   ├── __init__.py
│   ├── base_agent.py              # Base agent interface
│   ├── product_parser_agent.py    # Product parsing agent
│   ├── question_generation_agent.py  # Question generation agent
│   └── comparison_agent.py        # Comparison agent
│
├── logic_blocks/
│   ├── __init__.py
│   ├── base_block.py              # Base logic block interface
│   ├── benefits_block.py          # Benefits content block
│   ├── usage_block.py             # Usage content block
│   ├── safety_block.py            # Safety content block
│   ├── price_block.py             # Price content block
│   └── ingredients_block.py       # Ingredients content block
│
├── templates/
│   ├── __init__.py
│   ├── base_template.py           # Base template interface
│   ├── faq_template.py            # FAQ page template
│   ├── product_template.py        # Product page template
│   └── comparison_template.py     # Comparison page template
│
├── outputs/
│   ├── faq.json                   # Generated FAQ page
│   ├── product_page.json          # Generated product page
│   └── comparison_page.json       # Generated comparison page
│
├── docs/
│   └── projectdocumentation.md    # This file
│
├── orchestrator.py                # Main orchestrator
├── main.py                        # Entry point
└── README.md                      # Project README (if needed)
```

---

## Execution

Run the system:

```bash
python main.py
```

This will:
1. Load the input product data
2. Execute the complete pipeline
3. Generate all three JSON output files
4. Save them to the `outputs/` directory

---

## Design Decisions

### Why Agent-Based Architecture?

- **Single Responsibility**: Each agent has one clear job
- **Testability**: Agents can be tested independently
- **Extensibility**: New agents can be added without modifying existing ones
- **Maintainability**: Clear boundaries make code easier to understand

### Why Logic Blocks?

- **Reusability**: Blocks can be used across multiple templates
- **Composability**: Complex content can be built from simple blocks
- **Testability**: Each block can be tested in isolation
- **Separation of Concerns**: Content logic separated from structure

### Why Templates?

- **Structure Definition**: Templates define output schema explicitly
- **Consistency**: Ensures all pages follow the same structure
- **Validation**: Templates can validate dependencies before rendering
- **Flexibility**: Easy to modify output structure without changing agents

### Why Sequential Pipeline?

- **Simplicity**: Easy to understand and debug
- **Correctness**: Ensures dependencies are satisfied
- **Future-Proof**: Can be parallelized later if needed

---

## Conclusion

This system demonstrates a production-ready, modular multi-agent architecture for content generation. It emphasizes:

- **Clear boundaries** between components
- **Explicit data flow** through message passing
- **Reusable components** (logic blocks, templates)
- **Extensible design** for future enhancements
- **Production-quality code** with proper error handling

The system successfully generates three structured JSON pages from raw product data through a coordinated pipeline of specialized agents, meeting all specified requirements.

