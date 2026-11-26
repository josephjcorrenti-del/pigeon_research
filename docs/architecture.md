# Pigeon Research - Architecture

## Purpose

Integrate historical and modern pigeon research into
a reproducible data engineering platform.

## Data Flow

Research Sources
    |
    v
Bronze - Raw Data
    |
    v
Silver - Standardized Research Data
    |
    v
Gold - Analytical Research Data

## Dependencies

pigeon_research
    |
    v
data_engineering_core
    |
    v
Databricks / PySpark / Delta Lake / Unity Catalog

## Initial Research Source

Charles Darwin.

The Variation of Animals and Plants Under Domestication.

Chapters V and VI.

## Implementation Status

Repository structure established.

Detailed data models, storage configuration and pipeline
interfaces have not yet been defined.
