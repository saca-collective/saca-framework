# Overview

A serverless function is a small, independently deployable unit of compute that executes in response to events. It runs code without requiring the user to manage servers, operating systems, or runtime infrastructure. Instead, the underlying platform automatically handles provisioning, scaling, execution, and resource management.

At its core, it is a way to express *behaviour* rather than *infrastructure*: you define what should happen when something occurs, and the platform ensures it runs reliably when needed.
# Motivation

Modern systems—particularly those dealing with environmental monitoring, climate modelling, and ecological intelligence—are increasingly event-driven. Data arrives continuously from distributed sources such as sensors, satellites, field devices, and simulation outputs. Traditional always-on compute models often struggle to match this variability efficiently.

Serverless functions emerged to address a specific mismatch: workloads that are sporadic, unpredictable, or highly parallel do not justify permanently provisioned infrastructure. In many climate and nature-focused systems, computation is often reactive—triggered by thresholds, new data arrivals, or external signals—rather than continuous.

This creates a need for compute that is *elastic by default*, allowing systems to respond instantly to environmental change without incurring constant operational overhead.
# Description

A serverless function can be understood through a few fundamental dimensions: its execution model, its trigger mechanisms, its state characteristics, and its operational boundaries. These dimensions define how it behaves within a broader system.
## Execution Model

Serverless functions execute in short-lived environments that are provisioned on demand. Each invocation is independent, meaning there is no guarantee of shared memory or continuity between runs. This encourages designs that treat each execution as a stateless transformation of input to output.

Because execution environments are ephemeral, systems must externalise state to dedicated services such as databases, object stores, or caches. This separation reinforces a clean boundary between compute and persistence.
## Event-Driven Triggers

The primary mechanism for invoking a function is an event. These events may originate from data streams, messaging systems, storage updates, API requests, or scheduled timers.

In environmental and climate systems, events often represent real-world changes: a sensor threshold being exceeded, a new satellite image becoming available, or a model simulation completing a step. This makes serverless functions particularly well-suited to reactive processing pipelines.
## Statelessness and Determinism

Functions are designed to be stateless between invocations. While they may read and write external state, they do not retain memory of prior executions. This simplifies scaling and recovery, but places responsibility on the surrounding architecture to manage consistency.

Statelessness also encourages deterministic design patterns, where given the same input and external state, a function produces a predictable output.
## Scaling and Concurrency

Scaling is typically automatic and horizontal. Each event can trigger a separate execution instance, allowing thousands of concurrent invocations without pre-provisioned capacity planning.

This model is particularly effective for workloads involving large-scale environmental data ingestion or parallel simulation processing, where bursts of activity are common.
# Context

Within a broader system, serverless functions act as fine-grained units of computation embedded within event-driven pipelines. They rarely operate in isolation; instead, they sit between systems, transforming, enriching, or routing data as it flows through an architecture.

They often bridge the gap between infrastructure components such as messaging systems, storage layers, and analytical engines. In geospatial or climate-oriented systems, they might transform raw sensor readings into structured observations, trigger downstream modelling workflows, or annotate incoming data with contextual metadata.

Their role is typically *transitional*: they do not own data or long-running processes but instead mediate and react to change within the system.

# Examples

## Example - Sensor Threshold Detection in Environmental Monitoring

A distributed IoT network monitors river water levels across a floodplain. Each sensor streams readings into an event ingestion system. When a reading exceeds a defined threshold, a serverless function is triggered.

The function evaluates the reading against contextual data such as upstream rainfall and terrain models. If flood risk is elevated, it publishes an alert event to downstream systems responsible for public warning and emergency response coordination.

In this case, the function acts as a rapid decision layer, converting raw environmental signals into actionable intelligence.
## Example - Satellite Imagery Preprocessing Pipeline

A remote sensing platform receives new satellite imagery throughout the day. Each time a new image is stored in object storage, a serverless function is invoked automatically.

The function performs lightweight preprocessing tasks such as format conversion, tiling, and metadata extraction. It then writes the processed outputs back to storage and emits an event for downstream machine learning models to consume.

Here, the function acts as a data refinement stage within a larger analytical pipeline.
## Example - Event-Driven Climate Model Simulation Step

A climate modelling system runs large-scale simulations in discrete steps. Each completed step emits an event describing the updated model state.

A serverless function listens for these events and performs orchestration tasks: validating outputs, checkpointing simulation state, and scheduling the next computational step in the workflow.

In this scenario, the function acts as a lightweight orchestration and control mechanism within a long-running scientific computation.
# Types

Serverless functions appear in different forms across cloud ecosystems, though the underlying concept remains consistent.

Common implementations include:
* AWS Lambda (event-driven compute functions)
* Azure Functions (serverless event execution)
* Google Cloud Functions / Cloud Run Functions (event-triggered execution environment)
* IBM Cloud Functions (Apache OpenWhisk-based model)
* Oracle Functions (Fn Project-based serverless compute)

Some platforms extend the concept to container-based variants, where functions run within lightweight container abstractions for greater control over runtime environments.
# Adopt

Serverless functions are most appropriate when computation is inherently event-driven, short-lived, and stateless. They are particularly effective in systems where workloads are unpredictable or where responsiveness to external change is more important than sustained compute throughput.

They also reduce the operational burden of managing infrastructure, which can be valuable in domains where engineering effort is better directed toward scientific modelling, data interpretation, or domain-specific logic.

However, adoption should be considered in relation to system complexity. They are most effective when embedded within well-structured event-driven architectures rather than used as a general-purpose compute replacement.

Key reasons to adopt include:
* Natural fit for event-driven environmental and sensor-based systems
* Automatic scaling for highly variable workloads
* Reduced infrastructure management overhead
* Strong alignment with data pipeline and streaming architectures
* Efficient handling of bursty or intermittent computation
# Reject

Serverless functions are less suitable in systems that require long-running processes, tight control over execution environments, or high-performance compute consistency. They can introduce complexity when used as a substitute for structured service design or when stateful behaviour is forced into stateless constructs.

They may also be inappropriate where predictable low-latency performance is critical, as cold starts and platform overhead can introduce variability.

Reasons to avoid include:
* Workloads requiring long-running or continuous execution
* Heavy compute tasks requiring specialised hardware control (e.g. GPU-intensive modelling)
* Systems requiring persistent in-memory state
* Strict latency guarantees under all conditions
* Complex interdependent workflows better suited to orchestrated services
# Benefits

The primary advantage of serverless functions lies in their ability to abstract away infrastructure concerns while enabling highly responsive, event-driven computation. This allows teams to focus on domain logic rather than provisioning and scaling systems.

They also enable fine-grained decomposition of system behaviour, which can improve modularity and scalability when used appropriately.

Key benefits include:
* Automatic scaling in response to demand
* Reduced operational overhead
* Pay-per-execution cost model
* Strong integration with event-driven systems
* Rapid development and deployment cycles
# Costs

While serverless functions reduce infrastructure management effort, they introduce new forms of architectural and operational complexity. Systems must be designed with statelessness and distributed coordination in mind, which can increase design overhead.

Cost models can also become less predictable under sustained high-throughput workloads compared to provisioned compute.

Key costs include:
* Increased architectural complexity in distributed state management
* Potential inefficiency for sustained or high-throughput workloads
* Vendor-specific deployment and runtime constraints
* Debugging and observability challenges in distributed execution
* Cold start latency in some environments
# Risks

The primary risks of serverless functions arise from overuse or misuse outside their intended design envelope. When used for inappropriate workloads, they can lead to fragile system boundaries and hidden operational inefficiencies.

Another risk is tight coupling to provider-specific event models and execution semantics, which can increase migration complexity.

Key risks include:
* Over-fragmentation of system logic into excessive small functions
* Hidden coupling to vendor-specific execution environments
* Difficulty reproducing production-like behaviour locally
* Reduced visibility across distributed execution flows
* Latency unpredictability under certain scaling conditions
# Story

A coastal resilience monitoring organisation built a platform to process real-time tidal and weather data across multiple regions. Initially, their system relied on continuously running compute services to ingest sensor streams, process thresholds, and trigger alerts for storm surge risk.

As sensor density increased and data patterns became more irregular, the always-on infrastructure began to show inefficiencies—resources were underutilised during calm periods but strained during storm events. The engineering team also found that scaling policies were increasingly difficult to tune as event volume became more unpredictable.

They transitioned key parts of the ingestion and alerting pipeline to serverless functions. Each sensor event triggered lightweight processing steps that enriched readings with tide models and geographic context before publishing results to downstream alerting systems.

This change significantly improved elasticity during peak storm activity and reduced idle compute costs. However, it also introduced new challenges: debugging distributed event chains became more complex, and ensuring consistent ordering of events required additional coordination components.

Over time, the system stabilised into a hybrid model—serverless functions handling reactive processing and traditional services managing stateful coordination and long-running analytical workloads.
