# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

langchain-react-workflow — a LangChain + React workflow application (early stage, no source code yet).

## Development Environment

- Uses GitHub Codespaces with a devcontainer (`.devcontainer/devcontainer.json`)
- Node.js installed via devcontainer features
- Claude Code CLI installed globally via `postCreateCommand`
- Python tooling expected based on `.gitignore` configuration (virtualenvs, pytest, Django/Flask artifacts)

## Current State

This repository contains only initial scaffolding. No build, lint, or test commands are configured yet. As the project grows, update this file with:
- Build/test/lint commands from `package.json` or `pyproject.toml`
- Architecture overview and key entry points
- Environment variable requirements
