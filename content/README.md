# Multi-Agent Content Generation System

A production-grade, modular multi-agent system that automatically generates structured, machine-readable content pages from product data.

## Overview

This system transforms raw product data into three structured JSON content pages:
- **FAQ Page** (18+ categorized questions)
- **Product Description Page** (comprehensive product information)
- **Comparison Page** (Product A vs fictional Product B)

## Architecture

The system follows a modular, agent-based architecture:
- **Agents**: Specialized workers with single responsibilities
- **Logic Blocks**: Reusable content transformation functions
- **Templates**: Output structure definitions
- **Orchestrator**: Pipeline coordinator

## Quick Start

```bash
# Run the system
python main.py
```

Output files will be generated in the `outputs/` directory:
- `faq.json`
- `product_page.json`
- `comparison_page.json`

## Project Structure

```
├── agents/              # Agent implementations
├── logic_blocks/        # Content transformation blocks
├── templates/           # Output templates
├── outputs/             # Generated JSON files
├── docs/                # Documentation
├── orchestrator.py     # Pipeline orchestrator
└── main.py             # Entry point
```

## Requirements

- Python 3.7+
- Standard library only (no external dependencies)

## Documentation

See `docs/projectdocumentation.md` for comprehensive system design documentation.

## Design Principles

- **Single Responsibility**: Each agent has one clear job
- **No Global State**: All data flows through explicit message passing
- **Modularity**: Components can be extended independently
- **Production Quality**: Error handling, validation, and clear interfaces

