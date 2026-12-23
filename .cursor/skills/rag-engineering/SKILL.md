---
name: rag-engineering
description: >-
  Designs local RAG for Voice_chat_YP knowledge content: chunking, embeddings, retrieval, reranking, freshness, evaluation. Use when building knowledge ingestion — never for authoritative prices or availability.
---

# rag-engineering

## Purpose

Retrieve explanatory knowledge while keeping transactional facts authoritative.

## Activation conditions

Knowledge base, embeddings, vector search, document Q&A design.

## Required context

`app/knowledge/`, local-first rules, data freshness requirements.

## Recommended workflow

1) Separate marketing/knowledge docs from inventory DB. 2) Chunk + metadata. 3) Local embeddings only. 4) Evaluate retrieval. 5) Cite sources; refuse unverifiable transactional claims.

## Technical requirements

Local embeddings; metadata filters; hybrid search when justified; evaluation set.

## Project-specific constraints

Prices/availability MUST come from structured verified data, not approximate RAG hits.

## Common mistakes

Using RAG as source of truth for inventory; stale indexes; cloud embedding APIs.

## Verification checklist

- [ ] Local embeddings
- [ ] Source grounding
- [ ] Freshness strategy
- [ ] No price-from-RAG

## Expected deliverables

RAG design/code + evaluation notes + explicit boundary to transactional data.

## Relevant official documentation references

project `docs/ARCHITECTURE.md`; local embedding model docs as selected later
