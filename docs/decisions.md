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

- The project shall consume reusable data engineering
  functionality from data_engineering_core.
- Generic data engineering functionality shall not be
  unnecessarily duplicated within this project.
- Domain-specific logic shall remain within this project.
- The project shall follow applicable core standards for
  configuration, processing, logging, auditing, error handling,
  provenance, cross-platform development and documentation.
- Project-specific configuration values, physical storage
  locations, data models and operational policies shall remain
  the responsibility of this project.

## 003 - Execution Platform

- Databricks shall be the initial execution platform.
- Python, PySpark and SQL shall be the primary implementation
  languages and processing interfaces.
- Delta Lake and Unity Catalog shall be the primary structured
  storage and governance technologies.

## 004 - Medallion Architecture

- The project shall use Bronze, Silver and Gold layers.
- Bronze shall preserve original source data, raw records
  and required source history.
- Silver shall contain standardized, validated, cleansed
  and integrated research observations.
- Silver shall support data discovery and exploratory analysis.
- Gold shall contain dimensional models, facts, dimensions
  and research-oriented analytical datasets.
- Gold shall provide reporting datasets appropriate for
  end-user consumption.
- Dimensional models and reporting datasets shall remain
  logically distinguishable.
- Physical data models shall be established in response
  to actual source data and research requirements.
- Silver and Gold datasets shall be reproducible from
  retained upstream data wherever practical.

## 005 - Source Preservation

- Original research material shall be preserved.
- Transcription and transformation shall not silently
  replace original source values.
- Research observations shall retain source provenance.
- Historical terminology shall be preserved alongside
  standardized terminology where appropriate.
- Original source filenames shall be preserved.
- Source acquisition metadata shall utilize the provenance
  contracts provided by data_engineering_core.
- Source acquisition dates shall remain distinguishable
  from publication and processing dates.
- Source file integrity shall be verifiable using
  SHA-256 checksums where applicable.
- Downloaded and manually transcribed material shall
  remain distinguishable.
- Missing source metadata shall not be fabricated.
- Original acquired material shall not be overwritten
  during ordinary pipeline execution.
- Native Unity Catalog lineage shall be utilized
  where appropriate.

## 006 - Scientific Integrity

- Observed, inferred, predicted and simulated data shall
  be distinguishable.
- Uncertainty and conflicting observations shall be
  preserved where appropriate.
- Historical observations shall not be presented as
  modern genetic evidence.

## 007 - Initial Research Scope

- The initial research source shall be Charles Darwin's
  The Variation of Animals and Plants Under Domestication.
- The initial pipeline shall focus on pigeon research
  contained in Chapters V and VI.
- Modern genomic datasets shall be introduced after the
  initial end-to-end pipeline is established.

## 008 - Professional Relevance

- The project shall follow professionally relevant
  data engineering practices.
- Technology selection shall favor mature and supported tools.
- Certification objectives may inform development but
  shall not override research or engineering requirements.

## 009 - Development Governance

- The TODO list shall define the development roadmap.
- Architectural decisions shall govern implementation.
- Changes shall be small, inspectable and independently
  testable where practical.
- Major design changes shall be discussed before implementation.
- A TODO item shall not be marked complete until its
  acceptance requirements have been satisfied.

## 010 - Automated Testing Standards

- The project shall follow automated testing standards
  consistent with data_engineering_core.
- Tests shall favor explicit behavior verification,
  readability, maintainability and reproducibility.
- Related tests shall be logically grouped.
- Duplicated test setup shall be reduced through reusable
  fixtures or helper functions where appropriate.
- Distinct research, transformation and data quality
  scenarios shall retain independent test coverage.
- Unit testing and Databricks integration testing shall
  be treated as distinct responsibilities.
- Research data validation shall include verification
  of source preservation, provenance and transformation
  correctness where applicable.
- Existing automated tests shall pass before implementation
  changes are considered complete.

## 011 - Environment Separation

- Development and production research data shall be
  logically separated.
- The initial development environment shall use the
  sandbox catalog.
- The initial production environment shall use the
  pigeon_research catalog.
- The initial environment names shall be dev and prod.
- Both environments shall use consistent logical
  Bronze, Silver and Gold schema names.
- Project-wide configuration shall establish common
  processing defaults and project standards.
- Environment-specific configuration shall establish
  physical data and operational storage locations.
- Environment selection shall be explicit.
- Python implementation and transformation SQL shall not
  require modification solely to switch execution environments.
- Development and integration testing shall target the
  development environment unless another environment
  is explicitly required.
- Production research data shall not be used as the default
  target for development or experimental processing.
- Environment selection and configuration resolution
  shall utilize reusable functionality provided by
  data_engineering_core.

## 012 - Data Standardization

- Original source data shall be preserved before
  standardization.
- Data standardization shall primarily use standalone
  Spark SQL transformations.
- Untyped delimited source data shall initially be read
  as strings unless an explicit schema is provided.
- Existing typed datasets shall retain their data types
  unless explicitly transformed.
- Text encoding shall default to UTF-8.
- General delimited text shall default to the pipe delimiter.
- CSV files shall default to the comma delimiter.
- TSV files shall default to the tab delimiter.
- Delimiter and other format-specific defaults may be
  explicitly overridden.
- Header presence shall be explicitly configured for
  delimited source files.
- Automatic schema inference shall be disabled by default
  for untyped delimited source data.
- Malformed record handling shall default to FAILFAST
  where supported.
- Source whitespace shall be preserved during acquisition
  and standardized where appropriate during transformation.
- Dates shall use native DATE data types where applicable.
- Date display shall default to uppercase DD-MMM-YYYY.
- Date keys shall use integer YYYYMMDD values where required.
- Timestamps shall use native timestamp data types.
- The default processing time zone shall be UTC.
- Missing values shall use native SQL NULL internally.
- External missing value representations shall be configurable.
- Meaningful zero values and unknown classifications
  shall not be silently converted to NULL.
- Identifiers shall retain leading zeros where meaningful.
- Numeric precision and measurement units shall be
  explicitly defined where applicable.
- Source text case shall be preserved unless an explicit
  standardization rule requires modification.
- Production transformations shall favor explicit
  column selection.
- Invalid conversions shall remain distinguishable
  from missing source values.
- Duplicate records shall not be silently removed.
- Standardization rules shall remain configurable or
  explicitly defined in transformation SQL.

## 013 - Data Naming Conventions

- Project-defined filenames, tables, columns and logical
  dataset names shall favor lowercase snake_case.
- Names shall describe the purpose or contents of
  the associated dataset.
- Original source filenames shall be preserved.
- Intermediate datasets shall use the inter suffix
  where appropriate.
- Project-defined dataset and filenames shall avoid
  the abbreviations tmp, temp, bak and bkp.
- Filename date stamps shall use YYYYMMDD format.
- Date stamps shall primarily identify source acquisitions,
  snapshots and explicit point-in-time exports.
- Routine Silver and Gold datasets shall not require
  date stamps in their names.
- Intermediate datasets shall not require date stamps
  unless their purpose requires historical identification.
- Source, acquisition, processing and effective dates
  shall remain distinguishable.

## 014 - Data Lifecycle and Retention

- Original acquired source material shall be preserved.
- Ordinary pipeline execution shall not automatically
  delete original source material.
- Logical intermediate datasets shall remain
  execution-scoped by default.
- Persisted intermediate datasets shall have explicitly
  defined retention requirements.
- Persisted intermediate datasets shall remain available
  for troubleshooting following execution failures.
- Silver and Gold datasets may be rebuilt where upstream
  data and required processing definitions remain available.
- Required research and business history shall be
  explicitly preserved.
- Historical data preservation shall remain distinct
  from physical storage version retention.
- Retention policies shall cover applicable research data,
  intermediate datasets, logs, audit records, error records,
  execution metadata and provenance records.
- Retention policies may differ between development
  and production environments.
- Physical deletion shall require an explicit project policy.
- Dataset names shall not independently determine
  deletion eligibility.
- Retention and cleanup operations shall remain separate
  from ordinary pipeline execution.
- Physical deletion and cleanup operations shall be logged.
- Delta VACUUM operations shall follow explicitly
  established retention requirements.

## 015 - Data Access and Governance

- Unity Catalog shall provide the primary data access
  and governance mechanisms.
- Access shall follow the principle of least privilege.
- Authorized data engineers shall have appropriate read
  and write access across processing layers.
- Authorized analysts and BI developers may access
  Silver discovery datasets and Gold dimensional models.
- Reporting users shall receive access to designated
  Gold reporting datasets.
- Reporting users shall not automatically receive access
  to underlying facts and dimensions.
- Bronze access shall be restricted to authorized users.
- Operational metadata access shall be controlled
  independently of research data access.
- Permissions shall favor group-based administration.
- Broad inherited permissions shall not undermine
  intended dataset-level access restrictions.
- Development and production access shall be
  independently controlled.

## 016 - Data Quality

- The project shall utilize data quality contracts
  provided by data_engineering_core.
- Research-specific validation rules, thresholds and
  responses to violations shall be defined by this project.
- Validation rules shall reflect actual source characteristics
  and research requirements.
- Data quality violations shall remain distinguishable
  from technical execution failures.
- Invalid research observations shall not be silently
  discarded or corrected.
- Data quality reporting shall preserve applicable
  source and execution traceability.
- Audit metrics shall remain distinct from data
  quality enforcement.
- Reconciliation requirements shall be introduced
  in response to demonstrated research needs.
- Data quality functionality shall be developed
  incrementally as source data becomes available.

## 017 - Operational Monitoring and BI

- Operational monitoring and BI shall be established
  early in project development.
- Operational metadata shall remain logically separate
  from research data.
- The project shall utilize operational metadata contracts
  provided by data_engineering_core.
- Persistent operational storage locations shall be
  defined through project and environment configuration.
- Operational reporting shall make structured records
  readable and accessible to authorized users.
- Operational reporting shall include graphical
  representations of relevant metrics.
- Operational reporting shall support application logs,
  audit records, error records, execution metadata,
  source provenance and data quality results where available.
- Reporting shall support analysis of execution status,
  processing duration, record counts, configured audit
  metrics and failure trends.
- Operational records shall be traceable through
  execution and correlation identifiers.
- Reporting shall support filtering by environment,
  pipeline, execution and relevant dates.
- Databricks native BI and monitoring capabilities
  shall be utilized where appropriate.
- Operational data ingestion and transformation shall
  utilize data_engineering_core where practical.
- Operational data models shall be established in
  response to actual operational records.
- Operational reporting shall remain outside
  data_engineering_core.
- A separate reusable multi-project monitoring
  application shall be deferred.
