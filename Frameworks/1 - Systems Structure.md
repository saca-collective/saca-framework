A _system_ can be understood as any set of interacting parts that produces coherent behavior over time. Despite the enormous diversity of systems—ranging from physical, computational, biological or social—they share a small set of underlying structural and dynamic principles. The Universal Systems Framework is a compact way of describing these shared foundations in a domain-agnostic form.

At its core, the framework treats any system as a configuration of **state, boundaries, inputs, internal dynamics, constraints, and outputs**, with higher-order properties such as feedback, emergence, and adaptation arising from their interaction.

# Primitives

---

## State

The **state** of a system describes its condition at a given moment. It is the complete set of variables necessary to represent “what the system is doing right now.”

State can include physical quantities (temperature, mass, velocity), informational content (data, memory, beliefs), or structural properties (network connections, organizational roles).

The concept of state is essential because system behavior is defined as transitions between states over time.

### Examples

- A room’s temperature distribution and air pressure at a given moment
- The concentration of glucose, oxygen levels, and hormonal states in a bloodstream
- The distribution of opinions, trust levels, and resource holdings in a community
- The memory contents and register values of a running program

---

## Boundary

Every system is defined relative to a **boundary** that distinguishes it from its environment. The boundary determines what is considered internal to the system and what is external.

Boundaries may be physical (a cell membrane), logical (a software API), legal (an organization’s incorporation), or conceptual (a model’s scope).

Importantly, boundaries are not always rigid; many systems operate with porous or shifting boundaries that allow selective exchange with their environment.

### Examples

- The insulated walls of a thermodynamic container
- A cell membrane regulating molecular exchange
- The legal and institutional definition of an organization or nation-state
- The API surface of a microservice or software module

---

## Inputs

**Inputs** are influences originating outside the system boundary that affect its internal state. These may include energy, matter, information, signals, or disturbances.

Inputs connect the system to its broader context and provide the conditions under which it evolves. Without inputs, most systems would eventually reach static equilibrium or decay.

### Examples

- Heat energy entering a system from the environment
- Nutrients and oxygen entering an organism through respiration and digestion
- Immigration, information flows, or capital entering a society
- User requests or data packets arriving at a server

---
## Outputs

The **outputs** of a system are the observable effects it produces on its environment. Outputs may take the form of physical emissions, informational signals, decisions, or transformed materials.

Outputs are not separate from the system’s internal processes; they are the interface through which internal dynamics manifest externally.

### Examples

- Radiated heat or mechanical work performed by a system
- Waste products like CO₂, heat, or excretions
- Goods, services, cultural artifacts, or policy decisions produced by a society
- Rendered UI updates or API responses sent to users

---

## Dynamics

The internal **dynamics** of a system define how its state changes over time. These dynamics describe the rules, processes, or mechanisms that transform inputs and current state into future state and outputs.

Internal dynamics are what give a system its characteristic behavior, whether that is metabolic regulation in biology, instruction execution in computing, or decision-making in organizations.

### Examples

- Heat diffusion and fluid motion governed by physical laws
- Metabolic pathways regulating energy conversion and cellular function
- Decision-making processes, norms, and behavioral responses within institutions
- Execution of algorithms and scheduling of processes in an operating system

---

## Constraints

**Constraints** define the limits within which a system can operate. They shape the space of possible states and transitions.

Constraints may arise from:
- physical laws (energy conservation, thermodynamics)
- resource limitations (time, capacity, materials)
- structural rules (protocols, architectures, institutions)

Rather than being external to system behavior, constraints actively shape it by restricting and guiding possible evolution.

### Examples

- Conservation of energy and entropy limits
- Enzymatic limits and physiological tolerances of an organism
- Laws, cultural norms, and economic scarcity shaping social behavior
- Memory capacity, CPU cycles, and latency constraints

# Properties

---
## Feedback

A defining feature of many systems is the presence of **feedback loops**, where outputs influence future inputs or internal states.

- **Negative feedback** reduces deviation and promotes stability.
- **Positive feedback** amplifies change and can lead to rapid growth or instability.

Feedback introduces circular causality, meaning system behavior cannot be fully understood as a one-way transformation from input to output.

### Examples

- A thermostat adjusting heating based on measured temperature
- Blood glucose regulation via insulin and glucagon
- Market pricing adjusting supply and demand behavior
- Garbage collection or autoscaling triggered by system load

---

## Emergence

**Emergence** refers to system-level behavior that arises from interactions among components but is not easily reducible to them individually.

Examples include flocking behavior in birds, market pricing in economies, or consciousness in neural systems. Emergent properties are often scale-dependent and become visible only when many interacting elements are considered together.

### Examples

- Turbulence patterns arising from fluid flow
- Collective behavior of distributed software systems under load
- Conscious experience arising from neural activity
- Traffic congestion patterns emerging from individual driving decisions

---

## Adaptation

Some systems exhibit **adaptation**, meaning they modify their internal structure or dynamics in response to experience or environmental conditions.

Adaptation can occur through learning, evolution, optimization, or institutional change. In such systems, not only does the state evolve, but the rules governing state evolution may also evolve over time.

### Examples

- Crystallization patterns adjusting under environmental conditions
- Machine learning models updating weights via training data
- Immune system learning to recognize pathogens
- Cultural evolution and institutional reform in response to crises

---

## Hierarchy and Nesting

Systems are frequently organized in **hierarchical or nested structures**, where subsystems are embedded within larger systems.

Each level can be described as a system in its own right while simultaneously functioning as a component of a higher-order system. This recursive structure is a key feature of complex organization across domains.

### Examples

- Atoms → molecules → materials → macroscopic objects
- Functions → modules → services → distributed systems
- Cells → tissues → organs → organisms
- Individuals → groups → organizations → societies

---

# Examples

## Room Temperature Control

A heated room is defined by a **boundary** formed by its walls, insulation, and openings, which separates the internal air environment from the external climate. The **state** of the system is primarily the distribution of temperature, air pressure, and humidity within that boundary at any given time.

The system receives **inputs** in the form of external cold air leakage, solar radiation through windows, and energy supplied by a heating element. Its **internal dynamics** are governed by heat transfer processes: conduction through walls, convection within the air, and radiation exchange with surfaces. These dynamics continuously transform energy and redistribute temperature throughout the space.

These behaviors are shaped by **constraints**, such as the thermal properties of materials, the capacity of the heater, and the physical laws governing energy conservation and entropy. The system produces **outputs** in the form of heat loss to the external environment and maintained internal comfort conditions.

A **feedback loop** is introduced through a thermostat, which measures internal temperature and adjusts heating output accordingly. This creates negative feedback that stabilizes the system around a target temperature. From this interaction, a form of **emergent behavior** arises: perceived “comfort stability,” which is not located in any single component but in the coupling of sensing, control, and physical dynamics.

At a higher level of **hierarchy**, the room may be part of a building’s broader HVAC system, where multiple rooms interact through shared heating and cooling infrastructure. Over time, the system may exhibit limited **adaptation**, such as improved efficiency through user adjustments or smarter control algorithms.

## Market Economy

A market economy is bounded by a **legal and institutional boundary** that defines participants, property rights, enforceable contracts, and jurisdictional rules. The **state** of the system includes prices, inventory levels, capital distributions, labor availability, and consumer preferences at a given time.

The system receives **inputs** such as resource extraction, production, technological innovation, demographic changes, and external shocks like geopolitical events or natural disasters. Its **internal dynamics** consist of decentralized decision-making by firms, households, and institutions, all responding to price signals, expectations, and strategic incentives.

These dynamics operate under **constraints** including scarcity of resources, production capacities, regulatory frameworks, transaction costs, and physical limits of production technologies. These constraints shape which economic states are achievable and which are not.

The system produces **outputs** such as goods, services, wealth distribution changes, infrastructure development, and waste or environmental impact. **Feedback loops** are central: price mechanisms adjust supply and demand, interest rates influence investment behavior, and wage dynamics affect labor supply and consumption patterns. These loops can stabilize markets or amplify volatility depending on their structure.

From these interactions, **emergent phenomena** arise such as business cycles, inflationary regimes, inequality distributions, and innovation waves—macro-level patterns that are not directly controlled by any single actor but result from aggregate interactions.

At a higher level of **hierarchy**, the economy is nested within institutions, regions, and global trade networks, each influencing and being influenced by the others. Over time, the system exhibits **adaptation**, as institutions evolve, markets develop new instruments, and agents adjust strategies in response to changing conditions and accumulated experience.

## Distributed Computing System

A distributed API service exists within a **boundary** defined by its network interfaces, authentication layers, and infrastructure perimeter. The **state** of the system includes server loads, memory usage, active connections, queued requests, and database contents at any moment in time.

The system receives **inputs** in the form of user requests, inter-service calls, database queries, and external event streams. Its **internal dynamics** consist of request routing, load balancing, computation execution, caching behavior, and database transactions. These processes transform incoming requests into structured responses while maintaining consistency across distributed nodes.

The system operates under **constraints** such as CPU and memory limits, network bandwidth, latency requirements, consistency models (e.g., eventual vs strong consistency), and fault tolerance thresholds. These constraints define the feasible operating region of the system under varying loads.

Its **outputs** include API responses, data writes, logs, metrics, and triggered downstream events. A dense network of **feedback loops** regulates system behavior: autoscaling responds to traffic load, retry logic responds to failure rates, and monitoring systems adjust routing based on performance signals. These loops create stability under variable demand but can also introduce oscillations under certain conditions.

From these interactions, **emergent properties** arise such as perceived system reliability, latency distributions, and “smoothness” under load spikes—none of which are explicitly programmed at a single component level.

At the level of **hierarchy**, the service is composed of microservices, which themselves are composed of processes, threads, and hardware resources. It may also sit within a broader platform ecosystem, interacting with other services and external clients. Over time, the system may exhibit **adaptation**, such as evolving deployment strategies, shifting caching policies, or machine-learned routing optimizations based on observed traffic patterns.

# Unifying View

Bringing these elements together, any system can be abstracted as:

> A bounded set of state variables evolving over time through internal dynamics, under constraints, influenced by external inputs, and producing outputs that may in turn influence future states.

From this perspective, complexity does not arise from additional principles, but from the interaction and layering of these foundational ones.
