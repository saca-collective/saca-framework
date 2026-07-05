# Virtual Network

---

# Overview

A virtual network is a logically isolated network environment within a cloud platform. It provides a controlled space where resources can communicate with each other, define boundaries, and regulate how data flows both internally and externally.

At its simplest, it is the digital equivalent of a private network: a defined address space in which systems can be placed, connected, and protected according to clearly defined rules.

---

# Motivation

As systems moved from physical data centres into the cloud, one of the core challenges was preserving the fundamental properties of networking: isolation, control, and predictability. In traditional environments, networks were physically separated using switches, routers, and firewalls. In the cloud, this physical separation no longer exists in the same form.

Virtual networks emerged to recreate these properties in a software-defined manner. They allow multiple systems—often belonging to different organisations—to share the same underlying infrastructure while remaining securely isolated from one another.

In domains such as climate monitoring, smart grids, and environmental data platforms, systems often span diverse components: field devices, ingestion pipelines, analytical engines, and public-facing services. These components require clear communication pathways and strong boundaries, particularly when dealing with critical infrastructure or sensitive ecological data.

---

# Description

A virtual network can be understood as a composition of several interrelated concepts that together define how communication occurs. These concepts establish both structure and control, shaping how systems interact within and beyond the network boundary.

## Address Space and Segmentation

At the foundation of a virtual network is an address space—a defined range of IP addresses allocated to the network. This address space is subdivided into smaller segments, typically referred to as subnets.

Segmentation allows different parts of a system to be logically separated. For example, ingestion services, processing layers, and external interfaces can each reside in distinct subnets, enabling clearer control over communication pathways.

## Connectivity and Routing

Virtual networks define how traffic flows between components. Routing mechanisms determine how data moves within the network and how it reaches external destinations.

This includes both internal routing between subnets and external connectivity through gateways or peering relationships. In complex systems, such as distributed environmental monitoring platforms, routing policies can reflect geographic or functional boundaries.

## Isolation and Boundary Control

Isolation is a core property of virtual networks. Resources within one network are not inherently accessible from another unless explicitly connected.

Boundary control mechanisms—such as network security rules and firewall layers—govern which traffic is permitted. These controls operate at multiple levels, from subnet-level restrictions to fine-grained filtering of specific protocols and ports.

## Integration with External Systems

Virtual networks rarely exist in isolation. They often connect to on-premises infrastructure, partner systems, or other cloud environments.

This integration is typically achieved through secure connectivity mechanisms, allowing hybrid architectures. For example, a conservation organisation may connect field-based SCADA systems to cloud-based analytics platforms through a virtual network boundary.

---

# Context

Within a broader system, the virtual network provides the structural backbone that all other components rely upon. It defines where components live, how they communicate, and what boundaries exist between them.

In climate and environmental systems, this role is particularly important. Data often flows from edge environments (such as sensors or remote stations) into centralised platforms for processing and analysis. Along this path, the virtual network ensures that communication is controlled, secure, and observable.

It also enables separation of concerns. Public-facing services, internal processing pipelines, and sensitive data stores can each exist within distinct zones, reducing the risk of unintended access or propagation of failures.

---

# Examples

## Example - IoT Sensor Network for Flood Monitoring

A flood monitoring system collects data from thousands of river-level sensors distributed across a region. These sensors transmit data into a cloud-based ingestion layer.

The virtual network is structured with separate subnets for ingestion endpoints, processing services, and data storage. Network rules ensure that sensor data can only enter through designated entry points, and that processing components can access storage without exposing it externally.

In this system, the virtual network acts as a controlled boundary between external data sources and internal processing layers.

---

## Example - Smart Grid Control and Analytics Platform

A smart grid platform integrates real-time control systems with cloud-based optimisation and forecasting services. Control systems require strict isolation to maintain operational safety.

The virtual network separates control-plane systems from analytics workloads. Secure connectivity links the cloud environment to on-premises grid infrastructure. Routing and firewall rules ensure that only approved communication paths exist between control systems and analytical services.

Here, the virtual network enforces safety-critical boundaries while enabling controlled data exchange.

---

## Example - Geospatial Data Processing Platform

A geospatial platform processes satellite imagery and environmental datasets at scale. Data is ingested, processed, and served to downstream applications and researchers.

The virtual network defines distinct zones for ingestion, processing clusters, and public APIs. Internal communication between processing components is unrestricted within defined boundaries, while external access is tightly controlled through specific entry points.

In this case, the virtual network structures the system into clear layers, supporting both scalability and security.

---

# Types

Virtual networks are implemented across cloud providers with similar conceptual models but different terminology and capabilities.

Common implementations include:

* AWS Virtual Private Cloud (VPC)
* Azure Virtual Network (VNet)
* Google Cloud VPC Network
* Oracle Cloud Virtual Cloud Network (VCN)
* IBM Cloud Virtual Private Cloud

Some providers offer variations such as globally scoped networks or regionally isolated networks, influencing how systems are designed across geographic boundaries.

---

# Adopt

A virtual network is a foundational component for most cloud-based systems. It is particularly important where systems require clear separation of responsibilities, controlled communication paths, or integration with external infrastructure.

In domains dealing with environmental data, infrastructure systems, or critical monitoring, the ability to define and enforce network boundaries is essential for both security and operational integrity.

Key reasons to adopt include:

* Need for isolated environments within shared cloud infrastructure
* Requirement to control and audit communication between components
* Integration with on-premises or edge systems
* Support for multi-tier or layered system architectures
* Alignment with security and compliance requirements

---

# Reject

While virtual networks are broadly applicable, there are cases where their explicit management may introduce unnecessary complexity. Highly abstracted platforms or simple applications may not require detailed network configuration.

In some serverless or fully managed environments, networking concerns are intentionally hidden to simplify development, reducing the need for direct interaction with virtual network constructs.

Reasons to avoid include:

* Very simple systems with minimal integration or security requirements
* Fully managed platforms where networking is abstracted away
* Early-stage prototypes where speed of iteration outweighs structural concerns
* Small-scale workloads with no need for segmentation or isolation

---

# Benefits

Virtual networks provide a structured and secure foundation for building distributed systems. They enable clear separation between components while allowing controlled interaction, which is critical in complex, multi-domain architectures.

They also support scalability by allowing systems to grow within a defined address space and extend across regions or hybrid environments.

Key benefits include:

* Strong isolation between systems and environments
* Fine-grained control over communication pathways
* Support for secure hybrid and multi-cloud architectures
* Clear structuring of system layers and responsibilities
* Improved security posture through controlled boundaries

---

# Costs

Introducing a virtual network requires careful design and ongoing management. Address planning, segmentation strategies, and connectivity models must be defined upfront and maintained as the system evolves.

There is also an operational overhead associated with managing routing, security rules, and integration points, particularly in large or distributed systems.

Key costs include:

* Design complexity in address space and subnet planning
* Operational overhead in managing network configurations
* Potential for misconfiguration leading to connectivity issues
* Additional effort in monitoring and troubleshooting network behaviour
* Constraints introduced by initial design decisions

---

# Risks

The primary risks associated with virtual networks stem from their central role in system connectivity. Misconfiguration can lead to either overly permissive access or unintended isolation of critical components.

There is also a risk of increasing architectural rigidity if the network is not designed with future growth and change in mind.

Key risks include:

* Incorrect network rules exposing sensitive components
* Over-segmentation leading to unnecessary complexity
* Difficulties in evolving address space and topology over time
* Hidden dependencies between components through implicit network paths
* Challenges in diagnosing distributed connectivity issues
