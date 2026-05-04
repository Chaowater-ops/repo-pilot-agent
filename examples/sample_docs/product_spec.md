# Product Spec: RepoPilot Agent

## Problem

Developers often need to ask questions over large repositories and long engineering documents. Generic chatbots are not enough because the model needs structured context, source references, and a repeatable workflow.

## Goal

Build a local-first assistant that retrieves relevant files and asks a long-context model to produce grounded answers, architecture reviews, and coding task plans.

## Target users

- individual AI developers
- open-source maintainers
- startup engineering teams
- students building long-context agent demos

## Core workflows

1. Index a repository or documentation folder.
2. Ask a question about architecture, code, or product requirements.
3. Retrieve the most relevant chunks.
4. Send the retrieved context to the configured provider.
5. Return a grounded response with source references.

## Why a long-context provider is useful

The project requires long-context reasoning and coding-oriented synthesis. A strong provider can analyze large code/document contexts, generate implementation plans, and compare design options.
