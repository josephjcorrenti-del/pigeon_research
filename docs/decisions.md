# Architectural Decisions

## 001 - Project Purpose

Build a data engineering platform for historical and
modern pigeon research.

Research areas include:

- Historical observations.
- Breed characteristics.
- Genetics.
- Inheritance.
- Selective breeding.
- Pedigrees.
- Genetic diversity.

## 002 - Core Dependency

The project shall consume reusable data engineering
functionality from data_engineering_core.

Generic data access functionality shall not be
unnecessarily duplicated within this project.

Domain-specific logic shall remain within this project.

## 003 - Execution Platform

Databricks is the initial execution platform.

Python, PySpark and SQL are the primary implementation
languages and processing interfaces.

Delta Lake and Unity Catalog are the primary structured
storage and governance technologies.

## 004 - Medallion Architecture

The project shall use Bronze, Silver and Gold layers.

Bronze preserves original source data and raw records.

Silver contains standardized, validated and integrated
research observations.

Gold contains analytical and research-oriented datasets.

## 005 - Source Preservation

Original research material shall be preserved.

Transcription and transformation shall not silently
replace original source values.

Research observations shall retain source provenance.

Historical terminology shall be preserved alongside
standardized terminology where appropriate.

## 006 - Scientific Integrity

Observed, inferred, predicted and simulated data shall
be distinguishable.

Uncertainty and conflicting observations shall be
preserved where appropriate.

Historical observations shall not be presented as
modern genetic evidence.

## 007 - Initial Research Scope

The initial research source shall be Charles Darwin's
The Variation of Animals and Plants Under Domestication.

The initial pipeline shall focus on pigeon research
contained in Chapters V and VI.

Modern genomic datasets shall be introduced after the
initial end-to-end pipeline is established.

## 008 - Professional Relevance

The project shall follow professionally relevant data
engineering practices.

Technology selection shall favor mature and supported
tools.

Certification objectives may inform development but
shall not override research or engineering requirements.

## 009 - Development Governance

The TODO list defines the development roadmap.

Architectural decisions govern implementation.

Changes shall be small, inspectable and independently
testable where practical.

Major design changes shall be discussed before
implementation.

A TODO item shall not be marked complete until its
acceptance requirements have been satisfied.
