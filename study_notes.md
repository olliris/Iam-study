# IAM Certificate & Diploma · study notes

Independent study aid, not IAM-endorsed training or official exam questions. Examples are fictional; no employer production procedures are implied. Read the current official syllabus and recommended references.

[Audit](AUDIT_REPORT.md)

## M1 · Principles of Asset Management

### 1.01 · Line of sight (M1-L01)

#### From a business driver to a policy that changes decisions

*IAM Qualifications Syllabi v2.0 · 1.01, p. 4 · fictional case*

A regional emergency service is taking responsibility for a second district. Its current fleet meets the average workload, yet simultaneous calls leave one district uncovered. The change in demand is a business driver. The required outcome is continuity of cover in each district. Buying a vehicle is one possible response. Committing to the purchase before defining the outcome would close off alternatives such as a shared reserve.

First interview dispatchers and users to define what coverage means. Agree on the district boundary, hours, qualifying resources and acceptable interruptions. Ask finance about affordability and the operations lead about constraints. Compare the promise with evidence from busy periods. Resolve conflicting requirements through the authorised decision maker and record the assumptions behind the decision.

A policy gives a durable rule for choices. For example, maintain agreed cover when planning downtime and refer exceptions to the service owner. A strategy explains how to achieve that commitment over time. Compare staggered maintenance, reserve sharing and expansion against demand, response capability, dependencies, cost and uncertainty. A plan commits people, funding and dates. The planner might reserve a workshop slot, arrange cover and check dispatch readiness before release. These are illustrative roles and document choices.

En français, demande-toi ce qui restera vrai si le fournisseur change. Le principe de continuité relève de la politique. Le choix de mutualiser les réserves relève de la stratégie. Le créneau réservé et le responsable relèvent du plan.

**A director proposes a policy requiring a specific supplier to deliver two vehicles next March. What would you ask before approval?**

<details><summary>Check your reasoning</summary>

Ask which outcome is at risk and what evidence rules out alternative responses. Keep the durable decision principle in policy, justify the preferred sourcing model in strategy, and put approved quantities and dates in a funded plan or agreement. Check lead time and interim cover. An existing binding commitment is a constraint to record.

</details>

#### Start with a service that someone needs

Imagine an emergency service buying ten pumps. The pumps are assets because they can contribute value. Water delivery when requested is a service. Asset management connects decisions about those pumps to that service over time. An asset management system is the organisation’s arrangements for directing and controlling those decisions. HxGN EAM could support records and workflows within that system.

Work backwards. If a commitment needs eight pumps simultaneously and two are undergoing planned work, the remaining eight must all work. A ninth failure-free unit cannot be assumed. Before approving the schedule, establish a fallback, its mobilisation time and who may accept residual exposure. Measure the number actually deployable with trained staff at the required place. A target based only on mechanical availability misses this dependency.

En français, distingue la possession du matériel, le service rendu et les règles qui permettent de décider. Relie chaque indicateur à une décision concrète.

*IAM Syllabi v2.0 · 1.01 · p. 4–5*

**All ten pumps pass inspection but only six crews are available. Can you report readiness for eight simultaneous deployments?**

<details><summary>Check your reasoning</summary>

Assuming one crew per pump, six deployments are feasible. Report technical availability separately, escalate the capability gap and test cover before promising eight.

</details>

Asset management starts with organizational purpose, not with a maintenance schedule. Translate strategic outcomes into an asset management policy, strategic asset management plan (SAMP), measurable objectives, asset management plans (AMPs) and funded work. Trace each task back to an outcome and feed operational evidence back up to management. Alignment is vertical and horizontal: finance, engineering, operations and safety use consistent priorities.

**Example** · A rescue service translates its readiness objective into a minimum available fleet, a replacement plan, inspection work orders and a monthly availability report.

**Exam trap** · A list of PM jobs is not a strategy; it does not explain why those jobs create value.

### 1.02 · Value, assets and asset management (M1-L02)

#### Where asset management sits in an organisation

*Certificate + Diploma · IAM Qualifications Syllabi v2.0, 1.02, p. 4 · fictional fleet*

A transport operator promises an accessible service throughout its network. A lift has value because it helps passengers reach the train. Its motor is a component, a lift plus its controls forms a functional system, and the fleet of lifts can be managed as a portfolio competing for renewal funding. The operating contract, drawings and specialist knowledge also matter. Identify which assets the organisation will manage directly and which dependencies it will govern through agreements.

Consider three decisions. A technician identifies corrosion and diagnoses the likely loss of function. A service planner assesses diversions and passenger impact. Finance compares renewal with continued repair. Asset management brings these judgements into one decision over time. A professional working in this field must translate technical evidence into business consequences, challenge unsupported assumptions and communicate conflicts to the person with authority. Job titles alone confer no authority.

In a central model, a common team may set investment criteria and compare sites. Local staff still know about constraints that a fleet average conceals. A decentralised model puts decisions near users but needs common boundaries and escalation for shared risks. In either model, identify who decides, who supplies evidence, who carries out the work and who verifies the outcome. En français, le métier relie les compétences et les décisions au service attendu.

**The lift is owned by a landlord. The rail operator has no authority to alter it. What should the operator include in its planning?**

<details><summary>Check your reasoning</summary>

Record the dependency, agree how outages are notified, define an accessible alternative, test restoration arrangements with the landlord and monitor passenger impact. Respect ownership and authority. The operator can manage the service interface even when it cannot authorise physical changes.

</details>

#### Distinguish a management system from its software and its maturity

An asset is something with actual or potential value. A system of assets delivers a function through their interaction. The management system for asset management connects policy, objectives, responsibilities, information, delivery, assurance and learning. A digital register supports this work. It cannot settle an unresolved conflict between finance and service commitments.

Use the Anatomy capability model to find weak interfaces. Use a maturity assessment to judge how consistently the organisation can deliver in its context. Use an audit to examine evidence against declared criteria. A small organisation can manage a simple fleet well with modest technology. A sophisticated platform can coexist with unclear accountability.

*IAM Syllabi v2.0 · 1.02 · p. 4–5 · Anatomy §§5–6*

**A board asks for the highest maturity score everywhere. What should the assessor challenge?**

<details><summary>Check your reasoning</summary>

Identify the service need, consequence of failure, present capability and marginal value of improvement. Prioritise gaps whose closure changes outcomes and agree evidence for reassessment. A maturity scale is not a universal investment target.

</details>

An asset is something with actual or potential value to an organization. Asset management coordinates activities to realize value over time. Value depends on stakeholders and may include safety, service continuity, financial return, environmental outcomes and reputation. An asset management system is a management framework of policies, responsibilities, processes and evidence, not merely an EAM software package. Maintenance is one lifecycle activity, not the whole discipline.

**Example** · A breathing apparatus fleet delivers protected intervention capability; its value is not its book price or number of work orders.

**Exam trap** · An asset need not be expensive to be critical, and owning more equipment does not automatically create more value.

### 1.02 · Management system and ISO family (M1-L03)

#### Audit a digital service against the 2024 changes

*Certificate + Diploma · Further reading · ISO/TC 251 public change summary for ISO 55001:2024, §§4.5, 6.2.1, 7.6–7.7, 8.1, 8.3, 9.3, 10.3*

Imagine an external platform predicting failure of stockroom conveyors. Start at the value decision. What interruption matters, who can approve downtime and which trade-offs govern that choice? Trace the answer to strategic planning. Identify the data required to support the prediction and the operational knowledge needed to interpret it. A vibration history is data. Knowing that a recent sensor replacement changed the baseline is decision context.

Follow a recommendation into the life-cycle plan. Identify how the service provider reports changes, who checks the recommendation and how the team operates when the feed fails. At management review ask which decisions changed, whether the service improved and what new risks were created. This illustrates the topics highlighted by ISO/TC 251. It is not a clause checklist or a requirement to deploy predictive software.

**The supplier presents an accurate forecast and claims that predictive action is proven. Which evidence is missing?**

<details><summary>Check your reasoning</summary>

Ask what the organisation anticipated, what it did before the consequence occurred and whether the action had the intended effect. Include the option of a justified decision to monitor. A prediction alone does not establish an organisational response. Check the full standard and audit scope before recording any nonconformity.

</details>

#### Use the ten capabilities to investigate a service failure

*IAM Anatomy v4 (2024), §§5.1–5.4, pp. 28–33*

A capability describes what an organisation can repeatedly achieve. Reading the ten boxes as ten departments creates a problem. The same decision may need several capabilities, and one department may contribute to several of them. The older six-box picture and the newer ten-box picture group the work differently. When comparing an older guideline and a new assessment, map the activities and evidence before comparing scores.

Consider a fleet with increasing unavailability. Start with purpose and context to establish whom the service protects. Check leadership and governance for authority to adjust service. Check organisation and people for qualified cover. Translate demand into strategy and planning. Use decision-making to compare extra stock, faster repair and a different fleet configuration. Life cycle delivery implements the choice.

Information supplies records of actual demand and downtime. Risk management challenges dependence on a single workshop. Review and continual improvement tests whether downtime really fell. Value and outcomes asks whether users actually received the promised coverage. A shorter repair time is of little use if travel now dominates delay.

**A team has complete purchase, maintenance and disposal procedures. What evidence would you seek before rating the organisation effective?**

<details><summary>Check your reasoning</summary>

Trace an outage from the service lost through the decision criteria, alternatives, authority and operating records to the result for users. Look for evidence that the next plan changed when the outcome disappointed. En français, vérifie les liens entre les capacités et le résultat réellement obtenu.

</details>

ISO 55000:2024 provides terminology, overview and principles; ISO 55001:2024 specifies management system requirements; ISO 55002 offers application guidance. A system addresses context, leadership, planning, support, operation, evaluation and improvement. Management reviews performance and resources; audits evaluate evidence against criteria. A certificate of conformity does not prove that every asset is safe or every investment optimal. The IAM qualification is individual knowledge recognition, not organization certification.

**Example** · An organization sets its scope, assesses risk, documents decision criteria, checks results and improves the system after an audit.

**Exam trap** · Do not confuse ISO 55001 certification with certification of an individual or of a machine.

**A site has certified processes and a high failure rate. Which evidence would distinguish capability from results?**

<details><summary>Compare your answer</summary>

Separate the arrangements for making decisions, the ability to apply them and the effects actually realised. Sample recommendations from condition reports through to funded work and subsequent failures. If recommendations were consistently implemented, test whether the intervention addresses the failure mode. If never funded, examine governance and escalation. A conformity audit and a maturity assessment answer different questions.

</details>

### 1.03 · Business impact and lifecycle economics (M1-L04)

#### When the cheapest five-year option changes with the discount rate

*Certificate + Diploma · IAM Qualifications Syllabi v2.0, 1.03, p. 4 · worked extension*

Return to the M1-D03 alternatives. Both deliver the same service for five years. A requires 40,000 now and 8,000 at each year end. B requires 52,000 now and 5,000 annually. Assume constant purchasing power, a real discount rate of 5%, equal disposal costs and no differences in residual value. Ignore common costs only after confirming that they really cancel.

Use positive amounts for expenditure. The present cost difference B minus A is the initial premium of 12,000 less the present value of five annual savings of 3,000. For year t, divide the saving by (1 + r) raised to t, where r is the rate per year. The five factors are approximately 0.95238, 0.90703, 0.86384, 0.82270 and 0.78353. Their unrounded sum is about 4.32948. Present savings equal 3,000 × 4.32948 ≈ 12,988.43, using unrounded factors. B saves about 988.43 today.

Before recommending B, establish whether specialist parts create a longer recovery period. If a credible outage would breach a mandatory service floor, seek mitigation or reject the option. Otherwise price verifiable incremental consequences once and describe unpriced impacts. Le coût actualisé compare des dates différentes. La valeur dépend aussi du service et du risque.

**If B needs an extra service visit costing 1,200 at the end of year two, does it retain the cost advantage?**

<details><summary>Check your reasoning</summary>

Discount the visit by dividing 1,200 by 1.05². Its present cost is about 1,088.44. The revised difference is −988.43 + 1,088.44 ≈ +100.01 rounded after summing the cash flows. A becomes marginally cheaper. Verify the visit obligation and test sensitivity before treating such a small margin as decisive.

</details>

#### Trace value across departments

An output is something delivered, an outcome is what changes for the user and an impact can extend to other people or future periods. Completing a hundred work orders is an output. Restoring reliable coverage is an outcome. Reduced disruption to neighbouring services is a wider impact.

Compare the proposed decision with what would otherwise happen. Include work displaced elsewhere and test for unintended incentives. For a service contract, a shorter response guarantee may create little value if the supplier counts only acknowledgement and the user still waits for restoration.

*IAM Syllabi v2.0 · 1.03 · p. 4–5 · Anatomy §§3.5, 4*

**Which metric would you pair with the acknowledgement time?**

<details><summary>Check your reasoning</summary>

Time to verified recovery of the agreed function. Report unresolved cases and repeat failures so that quick administrative closure cannot hide poor outcomes.

</details>

Evaluate alternatives using whole-life costs, benefits and risk over an equivalent service horizon. Include purchase, installation, operation, maintenance, downtime, renewals and disposal less residual value. Discount future cash flows when timing matters. Consider service quality and non-monetary constraints separately rather than pretending all consequences can be priced.

**Example** · A cheap compressor needing frequent repairs may cost more over ten years than a higher-priced, maintainable unit.

**Exam trap** · Purchase price, depreciation and whole-life cash cost are different quantities.

### 1.04 · Operations and asset care (M1-L05)

#### Plan a refurbishment without promising unavailable capacity

*Certificate + Diploma · IAM Qualifications Syllabi v2.0, 1.04, p. 4*

A workshop must process 42 jobs this week. Two interchangeable benches can each handle five jobs per day over five working days. The theoretical maximum is 2 × 5 × 5 = 50 jobs. A two-day planned refurbishment removes 2 × 5 = 10 slots. The 40 remaining slots leave two jobs uncovered, even before allowing for retests. Check staffing, parts, access and when each job is due. A weekly total can hide a shortage on Monday.

Build the schedule backwards from the earliest deadline. Confirm authorised alternative capacity, identify transferable jobs and book the equivalent resources. Include instructions, evidence of completion and the person accepting the restored function. Track actual throughput, repeat work and outstanding demand daily. If a planned two-day outage becomes three, update remaining capacity and escalate the revised shortfall before promising delivery.

Repeated repairs can restore function while underlying deterioration continues. Compare refurbishment, time-limited life extension and replacement against future duty, condition evidence, support, ongoing costs and residual risks. Define a review date and withdrawal criteria for any extension. At retirement arrange continuity, authorised withdrawal, appropriate disposal and reconciliation of equipment, records and remaining obligations. En français, une capacité théorique ne suffit pas pour engager une date.

**A third day is lost and four jobs have confirmed external slots. How many still need an alternative?**

<details><summary>Check your reasoning</summary>

Internal capacity falls to 50 − 15 = 35. External slots lift the total to 39. The uncovered volume is 42 − 39 = 3 jobs. Verify that the external facility can meet the same acceptance conditions and delivery windows before counting those slots.

</details>

#### Convert a service promise into an operating plan

Operating plans specify demand, available assets, people, permitted operating conditions and actions when conditions change. A maintenance plan makes interventions possible. Coordination is needed because an asset reserved for work is unavailable to operations during that window.

For each shift establish required capability by location, identify restricted units and match competent personnel. Check the effect of taking each asset out of service. Record handover evidence and designate who can revise priorities if two demands coincide.

*IAM Syllabi v2.0 · 1.04 · p. 4–5 · Anatomy §7.7.4*

**The plan shows spare equipment but its qualified operator is assigned elsewhere. Does the reserve count?**

<details><summary>Check your reasoning</summary>

Only once an authorised arrangement can supply the operator within the response requirement. Equipment counts alone overstate capability.

</details>

Operations plans translate demand into service and staffing needs. Maintenance plans protect required function through appropriate preventive, condition-based and corrective tasks. Repair restores function, refurbishment renews capability, and decommissioning removes an asset safely. Review plans using actual failure history, legal obligations, capacity and risk. Control changes through approval and competent release to service.

**Example** · A failed safety-critical test triggers quarantine, corrective work, evidence review and authorized release rather than immediate return to duty.

**Exam trap** · A closed work order is not sufficient evidence that the asset is fit for use.

### 1.05 · External supply and accountability (M1-L06)

#### Select a supplier when offers use different clocks

*Certificate + Diploma · IAM Qualifications Syllabi v2.0, 1.05, p. 4*

Start with the business promise. A maintenance service needs a compatible spare, evidence of origin and return to service inside a defined outage window. Translate each into a measurable condition. State what starts and stops the clock, who checks evidence and which substitutions require prior approval. Apply mandatory acceptance conditions before comparing prices or scoring preferences.

Ask competing suppliers to trace one sample order through stock reservation, transport, installation support and recovery. One quotes next-day dispatch, another quotes two-day delivery to site. These promises cover different intervals. Ask for the same end point, investigate exceptions, assess peak capacity and compare total consequences, including fallback costs. A supplier's historical average may hide exactly the long delays that consume the reserve.

After award, reconcile incoming goods against agreed identity and condition. For services, review actual restoration and exceptions, investigate repeat misses and verify corrective action. Test the handover of data to an alternative provider while support is still available. En français, distinguer la livraison du bien, la conformité du service et la capacité rétablie.

**A supplier meets delivery time by sending a substitute with an unresolved compatibility question. What should the buyer measure?**

<details><summary>Check your reasoning</summary>

Record delivery time and acceptance separately. Refer the proposed substitution to the authorised reviewer and obtain evidence of compatibility. Track the time until a usable part and the restored service are available. Otherwise the supplier score rewards a delivery that left users waiting.

</details>

#### Who is the guiding mind when someone else owns the asset?

*IAM Anatomy v4, §§6.7–6.7.2, p. 40*

The guiding mind is where coherent objectives and decisions about value are brought together. It may rely on several people. Ownership of a pump, authority to alter its configuration, specialist knowledge and responsibility for service continuity can sit in different organisations. Map the decisions before naming the responsible parties.

In servitization, a provider might retain ownership and sell a specified pumping service. The customer defines demand, service limits and evidence of delivery. The provider may select, maintain and replace the machines under agreed conditions. In outsourced maintenance, the customer may still own the machines and decide renewal timing while the contractor executes tasks. Review the actual agreement in each case.

For a hypothetical rescue fleet, record who may change an inspection regime, who accepts residual risk, who verifies service after a change and who receives history at exit. Test the answers on an urgent substitution and a supplier insolvency. An organisation can lose decision capability gradually when every technical judgement moves to a supplier.

**A provider may change equipment without asking as long as availability remains high. Why might this be inadequate?**

<details><summary>Check your reasoning</summary>

Availability may omit compatibility, operator competence, data retention and common dependencies. Define change boundaries, evidence and escalation for material changes. En français, le décideur doit pouvoir justifier l’arbitrage et en contrôler les effets.

</details>

#### Specify what the owner must retain

Ownership, use and responsibility for decisions may sit in different organisations. Buying a service can transfer delivery tasks and some financial exposure. The buyer still needs enough capability to specify the outcome, understand duties, assess performance and protect continuity.

For a contracted test facility, define access to results, equipment identity, rejected items, response windows, changes to methods and exit records. Decide who may accept an exception. Verify those decisions on actual transactions rather than relying only on a monthly total.

*IAM Syllabi v2.0 · 1.05 · p. 4–5 · Anatomy §6.7*

**Why ask for data export before contract renewal?**

<details><summary>Check your reasoning</summary>

To prove that records and decisions can be reconstructed after transfer. Test the export against a sample of assets with non-standard histories while the incumbent can still resolve gaps.

</details>

Supplier selection should consider capability, quality, lifecycle support, delivery, risk and cost. Contracts define deliverables, standards, responsibilities, evidence, escalation and exit arrangements. Outsourcing execution does not remove the organization's accountability for managing its asset-related risks. Monitor performance and retain knowledge and records.

**Example** · An external test provider supplies traceable calibration and inspection evidence for equipment accepted by the service owner.

**Exam trap** · A low-cost bid can be poor value if lead times or missing records threaten readiness.

### 1.06 · Lifecycle stages and decision gates (M1-L07)

#### Carry one requirement across the whole life cycle

*Certificate + Diploma · IAM Qualifications Syllabi v2.0, 1.06, p. 4*

A laundry needs 60 completed loads in a ten-hour window. The minimum average flow is 60 ÷ 10 = 6 loads per hour. This says nothing about peak arrivals, downtime, drying or rework. First compare rescheduling, a service agreement, refurbishment and a new line. For a purchase, specify completed loads to the agreed quality under a stated mix, including the downstream constraint.

Require a demonstration against that mix, review access for repairs and agree what support and records are supplied. After installation, verify the integrated line with actual interfaces and competent staff. Record baseline throughput and failures. Compare operating evidence with the original requirement. A pump repair might restore the original flow, but a demand increase could require redesign or added capacity instead.

At renewal, decide what can transfer and how service continues during changeover. Record the withdrawal of old equipment, the disposition of parts and information, and remaining obligations. Feed the observed bottleneck back into the next specification. Le résultat attendu doit rester reconnaissable à chaque décision.

**The new washers handle eight loads per hour, but the only dryer can finish five. How should the acceptance case be assessed?**

<details><summary>Check your reasoning</summary>

Over ten hours the dryer can finish at most 50 loads under these assumptions, ten below the target. A washer-only test cannot demonstrate end-to-end capacity. Check the agreed contractual boundary before assigning liability, then resolve the system constraint and repeat the integrated test.

</details>

#### Treat lifecycle transitions as changes in accountability

An asset passes through need definition, development or purchase, commissioning, operation, interventions and final transition. Renewal can start another cycle while the old service still runs. Whole-life planning recognises that early design choices constrain later maintenance access and disposal.

At each transition specify what evidence demonstrates readiness, which risks remain, who accepts them and what happens if acceptance fails. For commissioning, include people, current instructions, initial maintenance tasks and baseline condition alongside performance tests.

*IAM Syllabi v2.0 · 1.06 · p. 4–5 · Anatomy §3.5.3*

**A new bench is installed and invoiced. What remains before operational handover?**

<details><summary>Check your reasoning</summary>

Demonstrate the required function under representative conditions and confirm records, resources, competence, support and accepted exceptions. Physical installation answers only part of the readiness question.

</details>

The lifecycle spans need definition, concept, design, acquisition, installation, commissioning, operation, maintenance, renewal and retirement. Decisions early in design influence future costs, safety, maintainability and obsolescence. Stage gates verify evidence before committing resources. Compare new purchases with alternatives such as life extension, sharing capacity or demand management.

**Example** · Before buying a washer, define throughput, compatibility, cleaning validation, utilities, spare parts and end-of-life arrangements.

**Exam trap** · The lifecycle does not begin when a serial number is created in the EAM.

### 1.07 · Risk and constraints (M1-L08)

#### Test a risk treatment for transferred consequences

*Certificate + Diploma · IAM Qualifications Syllabi v2.0, 1.07, p. 5 · fictional governance case*

A service proposes to close a local depot and rely on a remote reserve. Identify the objective first. A blocked road during a disruption could prevent the reserve arriving within the agreed window. Assess frequency over a stated period, plausible duration, users affected and uncertainty. Check whether the same event could disable the normal route and the reserve route together. A historical travel average omits the very condition in question.

Separate applicable law and regulatory conditions from contractual commitments, ethical concerns and wider social expectations. Confirm jurisdiction, applicability, evidence and ownership with competent advisers. Ask residents and workforce representatives who bears the longer delay. Even a compliant proposal may concentrate the burden on a community with few alternatives. Record the distribution of impacts and the decision rationale alongside monetary results.

Consider keeping local capacity, agreeing an independent route or changing the service design. For each measure identify what it changes, who implements it and which exercise or service record will establish effectiveness. Apply the authorised limits and escalate any unresolved exposure. En français, déplacer une conséquence vers un tiers peut masquer la perte pour le service.

**The transport contractor offers a penalty payment for late arrival. What part of the risk has changed?**

<details><summary>Check your reasoning</summary>

The agreement may offset some financial loss if enforceable and collectible. It does not shorten travel time or restore access. Test a fallback that changes arrival performance, then review the remaining service and community consequences.

</details>

#### Identify the owner of the residual decision

Risk describes uncertainty affecting objectives. An issue has already occurred, while uncertainty about its consequences can still create risk. Inherent exposure describes the defined baseline before credited controls. Residual exposure reflects controls actually in effect. A planned intervention belongs to a forecast until verified.

Assign ownership of the risk, the control and the action separately. A maintenance planner might deliver the change, a supervisor might check availability and the service manager might accept residual exposure within delegated limits. State when acceptance expires.

*IAM Syllabi v2.0 · 1.07 · p. 4–5 · Anatomy §7.9*

**A control is funded and a purchase order issued. Can the register show the lower residual exposure today?**

<details><summary>Check your reasoning</summary>

Record the expected future reduction separately. Keep the current exposure and temporary controls visible until commissioning and verification provide evidence.

</details>

Risk concerns uncertainty affecting objectives; assess causes, events, consequences, likelihood and uncertainty. Consider safety, environment, service, finance, legal and ethical constraints. Controls may prevent failure, reduce consequences or improve recovery. Evaluate residual risk and assign ownership; escalate risks beyond approved tolerance.

**Example** · Loss of a single test bench can delay certification of a fleet. A verified backup arrangement reduces the consequence of failure.

**Exam trap** · A low monetary value does not imply low risk; legal limits cannot simply be traded against savings.

### 1.08 · Information requirements and EAM (M1-L09)

#### Turn an EAM requirement into an acceptance test

*Certificate + Diploma · IAM Qualifications Syllabi v2.0, 1.08, p. 5 · fictional HxGN EAM design, no product behaviour assumed*

The fleet plan relies on a shared reserve. Dispatch needs to know whether a specific asset is available now. Specify a persistent equipment identifier, current service state, restriction reason, event time, version and source authority. Define who may record a restriction and who may later clear it. A scan supplies an identity. The authorised service record supplies the state.

For this exercise the service owner sets a maximum propagation delay of 60 seconds. Define it as elapsed time from a committed change to the corrected dispatch display. Use aligned clocks, test normal and peak load, and agree how stale or unavailable information is signalled. Require an agreed fallback decision when status is uncertain. Verify role permissions, history, reconciliation after an outage and recovery of pending events.

A restriction committed at 09:00:15 appears at 09:01:28. There are 45 seconds to the next minute, followed by 28 seconds, so the delay is 73 seconds. The record is accurate when read later but misses the agreed limit by 13 seconds. In the next plan review, compare such exceptions with periods when reserve cover was overstated. En français, la qualité des données dépend de la décision à prendre.

**A delayed message now replays the earlier available state. How should the acceptance test finish?**

<details><summary>Check your reasoning</summary>

Verify that the old event cannot silently override the later authorised restriction. Check version ordering, conflict visibility, retained history and the reconciliation owner. A fast display that reverts to stale information fails the decision requirement.

</details>

#### Build the smallest reliable information requirement

Information has value when it can change a decision in time. Specify the user and action before adding a field. For each item define the meaning, unit, source, permissible age and response to missing or disputed data.

A dispatch view needs current release status and restrictions. A renewal planner needs historical cost, condition and usage. Reusing the same refresh interval for both can leave one decision exposed while wasting resources on the other.

*IAM Syllabi v2.0 · 1.08 · p. 4–5 · Anatomy §7.8*

**Which would you correct first, missing paint colour on 200 assets or uncertain release status on one essential unit?**

<details><summary>Check your reasoning</summary>

Protect the release decision first if colour is irrelevant to service. Prioritise the consequence of a wrong decision rather than raw defect counts.

</details>

Asset information must support decisions. Define identifiers, ownership, hierarchy, location, condition, criticality, failure history, costs and maintenance requirements as appropriate. Data must be complete, accurate, current, consistent and accessible to authorized users. Select tools from business needs and integrate systems through controlled interfaces. Validate records at acquisition and maintain them through changes.

**Example** · A serialized regulator is a child asset with its own maintenance history; the consumable seal is normally inventory, unless individual traceability is required.

**Exam trap** · An RFID tag identifies an object; it does not prove serviceability or data quality.

### 1.02 · Stakeholders, governance and maturity (M1-L10)

#### Does the certificate establish excellence?

*Certificate + Diploma · Further reading · IAM Pathway to Excellence v3.0, December 2026, §§4.3.1–4.3.2, pp. 11–12*

A steering group wants to give every department a maturity rating of five because one business unit holds an ISO 55001 certificate. First identify what was assessed, where and when. A management system assurance result is bounded by its scope. A maturity review asks how a capability works, including subjects outside the certified system. An individual's qualification answers a different question again.

In this IAM model, 0 means Innocent, 1 Aware, 2 Developing, 3 Competent, 4 Optimizing and 5 Excellent. At 2, test whether the design has reached routine use. At 3, seek evidence of competent integrated practice. ISO 55001 conformity corresponds to this benchmark for the covered requirements. It cannot establish every additional capability. Beyond 3, assess the value of improvement in context. Record exceptions and the consequences for stakeholders alongside the rating.

**A logistics centre has procedures and a new dashboard. What evidence would support a claim of optimisation?**

<details><summary>Check your reasoning</summary>

Trace a decision changed by the dashboard. Compare service outcomes, total cost and exposure with a credible baseline. Investigate adverse exceptions and check whether benefits persisted when demand changed. A dashboard proves a tool exists. Evidence of changed practice and sustained value supports a higher maturity judgement. En français, distingue la conformité du système et la maturité de chaque pratique.

</details>

Stakeholders include asset users, owners, regulators, communities, workforce, suppliers and finance. Identify needs and constraints, resolve conflicts using transparent criteria and assign decision rights. Governance sets accountability and oversight; management executes. Maturity assessment compares current capability with desired capability and prioritizes improvements based on value rather than chasing a score.

**Example** · Operators want maximum availability while finance wants lower spend; an approved risk and service framework allows a justified decision.

**Exam trap** · A maturity assessment is not itself proof of ISO conformity.

### 1.03 · Cost, risk and performance trade-offs (M1-L11)

Optimization does not mean minimizing each cost or maximizing each KPI independently. Constraints may include statutory inspection intervals, minimum capacity and risk tolerances. Compare feasible options using a consistent decision framework; document assumptions and uncertainty. Where financial and non-financial effects conflict, seek authorized judgment rather than burying the conflict in a score.

**Example** · A fleet reserve increases cost but supports readiness when multiple assets undergo maintenance simultaneously.

**Exam trap** · Reducing OPEX while increasing unplanned downtime can destroy value.

### 1.01 · Tracing strategy into operational controls (M1-D01)

#### Audit a decision in both directions

*IAM Qualifications Syllabi v2.0 · 1.01, p. 4 · application*

Choose a work order in a fictional HxGN EAM implementation. Trace its asset identifier to the service function, the failure it is meant to prevent, the approved plan, the resource decision and the organisational outcome. Then work downwards from that outcome and look for functions without a funded task or alternative control. The first test detects unjustified activity. The second detects missing provision.

Suppose the service promises two usable vehicles throughout each required shift. Define one observation per shift, regardless of how many work orders it contains. Reconcile dispatch records with maintenance release times using the same clock. A signed work order establishes completion of the recorded work. A separate service record establishes whether the vehicle was actually available. A vehicle awaiting acceptance can therefore be maintained yet unavailable.

In 120 required shifts, 108 met the commitment, eight clearly failed and four have incomplete records. Verified coverage is 108 ÷ 120 = 90%. The best possible coverage is (108 + 4) ÷ 120 = 93.33%. Dividing by 116 gives 93.10% among observed shifts only. That changes the population and may bias the result if failures were harder to document. Even the upper bound falls below a 95% target, which requires 114 successful shifts.

For each failure, test three explanations. Were approved tasks missed? Did the plan create concurrent downtime even when followed? Did the demand assumption cease to hold? Assign the correction to the person who controls that decision. Recheck cover after implementation and monitor whether transfer delays in the other district increased.

**All eight failures occurred during planned servicing. Does the evidence justify replacing the maintenance contractor?**

<details><summary>Check your reasoning</summary>

Timing warrants investigation. Compare promised and actual release times, authorised overlaps, reserve deployment and dispatch decisions. If the contractor met its window but both districts relied on one reserve, the planning assumption needs review. If release repeatedly exceeded the agreed window, examine contractual evidence and recovery arrangements. Preserve the service outcome as the acceptance test for either intervention.

</details>

**Traceability of objectives**

Start at the required service, identify the asset function and trace the failure consequence to a specific funded task. A chain breaks when a team cannot explain what a missed task would change.

Relie chaque tâche à un résultat de service.

IAM Syllabi v2.0 pp. 4–5, topic 1.01

Build a traceability matrix rather than merely repeating an organizational goal. Begin with the required outcome, its stakeholder and measurement boundary. Identify the asset capability that enables it, the associated service standard, risks and accountable owner. Translate the policy commitment into strategic choices: which capability to preserve, expand, replace or outsource. Translate the choice into an asset plan with scope, budget, deliverables and review date, then into work instructions. Reverse the chain when actual performance deviates: test whether execution, the plan, strategic assumptions or the goal itself needs adjustment. Horizontal alignment is essential when finance, procurement and operations use different time horizons. Record approved exceptions and who accepts risk.

**Example** · A fictional response service sets a 95% readiness target for 120 breathing sets. The required minimum is 114 ready units. If 111 are ready, the gap is three, not nine. Trace the gap to test capacity, parts delays or failed units, then fund the intervention most likely to close it without reducing assurance.

**Exam trap** · A completed activity is an output; the readiness it delivers is an outcome. A green task dashboard does not prove that the service objective has been achieved.

**A director wants 98% of inspections closed on time. What would prove that users benefited?**

<details><summary>Compare your answer</summary>

Start with the service promise. Translate it into the number of functional units needed at each location by shift start. Measure fulfilled shifts against required shifts, then explain shortfalls through test queues, repair delays and release errors. A manager can close jobs early while the units remain unavailable. Reconcile a sample of closures to physical handovers and investigate mismatches.

</details>

### 1.02 · Asset management system, capability and maturity (M1-D02)

**Scope of the management system**

Scope sets services, locations, responsibilities and interactions. Legal title tells you little about dependence on a leased service. Record who controls each boundary and how performance crosses it.

Le périmètre suit aussi les dépendances.

IAM Syllabi v2.0 pp. 4–5, topic 1.02

Distinguish the physical equipment, the discipline coordinating its use, the governance system governing decisions, and the technology recording transactions. A software deployment can help the system without proving its effectiveness. ISO 55000:2024 provides concepts and vocabulary; ISO 55001:2024 specifies management system requirements; ISO 55002 provides guidance. Study the current edition rather than assuming old PAS 55 or 2014 terminology is identical. ISO/TC 251 highlights decision-making and value, SAMP, information and knowledge, lifecycle operations and predictive action in the 2024 revision. The IAM Anatomy v4 uses a broader capability view; its ten-box model and older six-box model are conceptual frameworks, not ten mandatory ISO clauses. A maturity assessment measures demonstrated capability, while a conformity audit tests specified requirements. Use gaps to prioritize an improvement roadmap.

**Example** · A company purchases a CMMS and has a complete asset list, but lacks agreed investment criteria and accountability for rejected safety tests. It has improved information capability, not established effective governance. Sample decisions and observed outcomes before judging maturity.

**Exam trap** · ISO 55001 certification applies to a defined organizational system; IAM qualifications recognize individual knowledge. Neither guarantees the reliability of a particular asset.

#### Reading the frameworks without mixing their purposes

Start with a service that must be delivered tomorrow. A pump can be in excellent physical condition while the organisation lacks the skills to restore it. Asset performance, capability of the organisation and conformity of the management system are different claims. Write one piece of evidence for each before reading on.

The Anatomy maps the discipline. Its version 4 uses a ten-box model. Earlier Subject Specific Guidelines were developed around the six-box and 39-subject structure of version 3. Use their technical guidance by subject and check edition before matching labels. The GFMAM Landscape third edition adds perspectives including governance and value realisation. None of these counts is the number of exam modules.

The Pathway considers maturity in context. A sensible improvement proposal names the service at risk, the capability shortfall, the cost of moving to a better state and the evidence expected afterwards. A maturity target for every activity at the same level ignores opportunity cost. A conformity claim instead requires explicit assessment criteria and evidence within a defined scope.

**A firm produces a certificate, a register and an excellent failure trend. Which proves the standby team can restore service on time?**

<details><summary>Compare your answer</summary>

None alone. Specify the service deadline, observe the team in representative conditions and time the complete return to service. The certificate concerns the assessed system, the register lists objects and the trend describes past results.

</details>

IAM Anatomy v4, IAM SSG overview, Pathway v3, GFMAM Landscape v3 and ISO/TC 251 overview

**A leased mobile workshop has no entry in the owned-equipment ledger. Should it sit outside the asset portfolio?**

<details><summary>Compare your answer</summary>

Follow dependency and control. Identify the service lost if the lease ends, who controls use and who holds maintenance records. Include the relevant service dependency within the management scope and document the interface with the owner. Confirm the accounting treatment separately with finance. An ownership list alone misses contractual and knowledge dependencies.

</details>

### 1.03 · Economics, service and total business impact (M1-D03)

**Investment impact**

Compare the future differences between options against one reference case. Record dates and signs before discounting. Show released staff capacity separately if the staffing bill stays unchanged.

Une heure libérée ne crée pas toujours une économie.

IAM Syllabi v2.0 pp. 4–5, topic 1.03

Construct an incremental comparison against a credible baseline. Separate direct financial flows, such as procurement, labour and energy, from monetizable business impacts such as lost production, and impacts better expressed in service or risk terms. A cost model is not a value model unless differences in delivered service are considered. For a common period, calculate purchase plus operating and renewal costs plus disposal less residual proceeds. Discount future cash flows when comparing time profiles. Identify uncertainty in usage, energy prices, failure rates and residuals. Use feasibility gates for non-negotiable safety, statutory and service obligations before ranking options. Record assumptions and avoid double counting lost revenue and lost contribution margin.

**Example** · Option A costs 40k plus 8k/year for five years; B costs 52k plus 5k/year. Undiscounted totals are 80k versus 77k. B is 3k cheaper, assuming equal service, no other costs and five-year horizon. Test whether B's proprietary parts create a continuity exposure.

**Exam trap** · Lowest initial price, lowest total cost and greatest whole-life value are three different conclusions.

**A two-hour outage delays 100 transactions. Each has a margin of 30. Eighty are recovered without extra cost. Additional recovery labour costs 200. Estimate incremental loss.**

<details><summary>Compare your answer</summary>

Only 20 margins disappear. Lost contribution is 20 × 30 = 600. Add 200 incremental labour for a total of 800. Check whether penalties, customer harm or capacity displaced by rescheduling change the result. Counting all revenue or adding absorbed overhead again exaggerates the cash impact.

</details>

### 1.04 · Operating plans, maintenance and retirement (M1-D04)

**Operating resource plan**

Translate task quantities into hours by skill and date. Compare the resulting load to usable hours after absences, access windows and competing commitments. A total headcount hides shift conflicts.

Vérifie la disponibilité réelle par compétence.

IAM Syllabi v2.0 pp. 4–5, topic 1.04

Start with the operating envelope: capacity, duty, environmental conditions, required availability and limits for safe operation. Identify operating tasks, preventive work, condition monitoring, corrective restoration and statutory inspections. Match tasks to failure behaviour and qualified resources, not just calendar habits. Forecast demand for tools, spares, staff and outage windows. Use actual operating hours, condition readings, failed tests and downtime to assess the plan. A controlled life-extension decision requires evidence that remaining capability meets requirements, with technical authorization and updated inspection arrangements. Retirement requires safe withdrawal, handling of hazards, disposal or transfer of records, and review of residual obligations. Ensure that physical withdrawal and system status changes are reconciled.

**Example** · A standby generator has few operating hours but can fail on demand. A run-hours service alone may miss dormant failure modes. Assess appropriate functional tests and manufacturer and regulatory requirements, record outcomes, and retain an authorized fallback during work.

**Exam trap** · A low number of breakdowns can reflect low use, missing reporting or hidden failures rather than effective maintenance.

**A pump is maintained on schedule but operates outside its design duty. How would you allocate the investigation?**

<details><summary>Compare your answer</summary>

Reconstruct flow, starts and load against the design envelope. Operations owns evidence of actual duty, engineering evaluates suitability, maintenance checks defects and strategy, planning examines changed demand. Bring the findings to one decision owner. Shorter service intervals may detect damage sooner while leaving the damage mechanism active.

</details>

### 1.05 · Supplier selection and retained accountability (M1-D05)

**Supplier acceptance**

Define the required outcome, documentary evidence, witness arrangements and authority for exceptions. A performance incentive can change behaviour without changing what the customer has a right to receive.

Le délai et la réception conforme sont deux critères.

IAM Syllabi v2.0 pp. 4–5, topic 1.05

Distinguish outsourcing the activity from outsourcing accountability. Define what service and evidence the organization needs, including acceptance criteria, traceability, competence, turnaround and failure reporting. Use risk-based prequalification, evaluate both current capacity and continuity of support, and identify dependencies such as proprietary tooling. A low-price vendor can create long lead times, unavailable spares or knowledge lock-in. Specify arrangements for nonconforming deliveries, escalation, audit access where appropriate, data handover and exit. During operation, monitor accepted outcomes as well as turnaround. Retain the internal ability to interpret evidence and decide whether an asset can be relied upon. Review supplier performance against the original business need.

**Example** · A contractor performs 100 inspections on schedule but six records omit serial numbers. The organization must establish which items were affected, assess whether the evidence is adequate, and arrange correction or repeat verification before release where required.

**Exam trap** · A supplier invoice, completed work order or penalty payment is not evidence that an asset satisfies acceptance criteria.

**A provider guarantees 99% availability but excludes time waiting for spares. Users experience 94%. Can both be right?**

<details><summary>Compare your answer</summary>

Write both clocks on a timeline. During 1,000 required hours, ten hours of included downtime and fifty excluded hours give 94% user availability. A contract using ten charged hours against 1,000 reports 99%. A contract removing excluded hours from the denominator gives a different result. Agree definitions and ownership of supply delays before comparing bids.

</details>

### 1.06 · Life-cycle stages and decision gates (M1-D06)

**Life-cycle transition**

Separate purchase, physical delivery, technical acceptance and transfer of responsibility. The gate record ties evidence to a named accepting authority and states the treatment of open conditions.

Identifier qui reprend la responsabilité.

IAM Syllabi v2.0 pp. 4–5, topic 1.06

Treat the lifecycle as a connected sequence of decisions rather than fixed age bands. At concept stage examine whether the service is necessary and whether a non-asset solution is possible. Design determines maintainability, compatibility, energy demand and future spare availability. Procurement commits specifications and commercial conditions. Installation and commissioning verify actual performance, configuration and operational preparedness. During use, monitor service and deterioration; decide whether to maintain, modify or renew using current evidence. Retirement addresses isolation, environmental obligations, transfer or disposal, and remaining contractual or financial consequences. Define approval gates at which evidence, risk and funding are reviewed. Capture lessons from each stage to improve future designs.

**Example** · A fleet replacement specification can require replaceable components, accessible diagnostic connections, spare support for a defined period and digital handover records. A more expensive design can be justified if it reduces future downtime or service risk.

**Exam trap** · Commissioning is not merely installation completion. An installed asset may not be ready to provide authorized service.

**An installation passes its technical test. What would you ask before accepting it into service?**

<details><summary>Compare your answer</summary>

Trace original requirements to witnessed results. Check configuration, outstanding defects, operator competence, support arrangements, data import and recovery plans. Separate physical delivery, acceptance of contractual deliverables and authority to operate. Assign every open point an owner, deadline and consequence. Escalate unresolved mandatory conditions to the authorised gatekeeper.

</details>

### 1.07 · Risk ownership and decision boundaries (M1-D07)

**Residual exposure**

Estimate exposure with verified controls in place. Compare it with decision limits and record any escalation. A financial model of average loss cannot determine who is empowered to accept the tail risk.

Le risque résiduel doit avoir un décideur habilité.

IAM Syllabi v2.0 pp. 4–5, topic 1.07

Write a risk scenario as cause, uncertain event and effect on a defined objective. Identify inherent exposure, existing controls and residual exposure. Assess likelihood in a stated time frame, severity across relevant impact categories and confidence in evidence. Distinguish exposure from criticality: criticality describes importance or consequence of loss, whereas risk also depends on uncertainty and controls. A register entry needs an accountable owner, treatment, deadline and escalation threshold. Treat mandatory legal requirements and approved intolerable risks as constraints, not bargaining points in a weighted score. Recognize opportunities and uncertainty that may improve value, such as changed demand or a new technology. Review risk when condition, duty, suppliers or external threats change.

**Example** · Two identical pumps have different service roles: one has a tested redundant unit and one is the sole supply. Their failure modes may match but system consequences and residual risk differ. Decide interventions from system function rather than asset model alone.

**Exam trap** · A 4×4 risk matrix score is a prioritization aid, not a calibrated probability or monetary loss.

**Two risks each have expected annual loss of 10,000. One can shut down every site. How should the board compare them?**

<details><summary>Compare your answer</summary>

Compare frequency, maximum credible consequence, recovery time and uncertainty as well as mean loss. A 1% annual chance of losing a million has the same expectation as a 50% chance of losing 20,000. Only the first might exceed a liquidity or continuity limit. Apply binding limits before ranking acceptable alternatives.

</details>

### 1.08 · Information requirements from decisions (M1-D08)

**Information requirements**

Identify the decision, decision maker and latest useful instant. Work backwards through collection, verification and distribution. Test a withdrawal just after the source refresh to expose the maximum lag.

La fraîcheur dépend du moment de la décision.

IAM Syllabi v2.0 pp. 4–5, topic 1.08

Define a decision-to-data map: for each decision specify the required fields, accuracy, update interval, source, accountable owner and consequence of error. A replacement decision might need condition, age, duty, supportability, cost history and service consequence; a technician needs current task instructions, identity and access controls. Do not collect every possible attribute just because an EAM screen permits it. Use persistent identifiers, controlled reference values, validation and reconciliation. Define system requirements as measurable acceptance conditions, including response time, access, availability, interfaces and recovery. Confirm that records remain current after installation, transfer, repair and retirement. Information value depends on decision usefulness, not record volume.

**Example** · A register of 500 assets has 480 populated serial numbers, but 15 of those are duplicates. Completeness is 96%; the duplicate problem is a separate uniqueness or accuracy issue. Validate against physical evidence and authoritative records.

**Exam trap** · A mandatory field can be complete and still wrong. A dashboard cannot compensate for uncontrolled source data.

**A maintenance dashboard is refreshed monthly. Dispatchers use it to release equipment. Diagnose the defect.**

<details><summary>Compare your answer</summary>

Identify the decision time. A monthly snapshot can support renewal planning but misses changes between refreshes. Define the authoritative status, permitted latency, release authority and behaviour when the source is unavailable. Test with an item withdrawn just after the snapshot. Completeness and timeliness need independent acceptance tests.

</details>

### Readiness and value

**A fictitious emergency response organization has 100 critical assets, 92 available, eight unavailable, and a service target of 95 available. Finance proposes reducing inspections to save CHF 12,000 annually. Operations wants to purchase ten additional units. Draft a one-page recommendation: define value, stakeholders, constraints, options, KPIs and decision authority.**

<details><summary>Compare your answer</summary>

Readiness is 92%, below target by three assets. First establish why eight are unavailable and which inspection obligations apply. Compare process improvement, repair capacity, spare availability, reserve and purchase options against service and risk constraints. Do not waive mandatory tests. Model lifecycle costs and measure availability, critical overdue work, actual turnaround and safety evidence. The asset owner and authorized leadership decide within agreed criteria. A valid recommendation explains the line of sight from readiness to work plans rather than merely choosing a vendor.

</details>

## M2 · Asset Management Policy, Strategy and Planning

### 2.01 · Context and policy alignment (M2-L01)

#### Challenge the corporate goal before drafting the policy

*Certificate + Diploma · IAM Qualifications Syllabi v2.0, 2.01, p. 6*

A utility proposes to cut the number of service counters. Its board wants lower cost while protecting access. The asset team can contribute before the goal is final. Show the travel burden by district, current use, alternative channels and the consequence of a digital outage. Ask affected users, including those absent from online surveys, what successful access means. Consider the opportunity to share premises with another provider.

Build a short decision record. For each requirement identify its source, affected group, evidence, uncertainty, time horizon and who can resolve a conflict. Obtain qualified advice on applicable obligations. Check how changing energy prices, extreme weather, transport provision and household connectivity could affect the plan. A trend becomes useful when it changes a forecast, design condition or review trigger.

Propose a corporate objective combining affordability with a defined minimum access standard for each district. The board decides the trade-off within binding constraints. Policy then requires service access to be demonstrated before closure decisions. Assign responsibility for checking results after implementation and reporting exceptions. La gouvernance précise qui doit répondre des conséquences et sur quelles preuves.

**Digital uptake rises while one remote district loses its last bus route. Is rising uptake enough to support closure?**

<details><summary>Check your reasoning</summary>

Check whether the affected users can reliably use the digital channel and what happens during an outage. Update the transport assumption for that district. Compare options such as a shared local counter and return the evidence to the decision owner before proceeding.

</details>

#### From a changing context to a defensible governance model

Context matters when it changes the service, a constraint or the authority to decide. List owners, customers, workers, neighbours and oversight bodies. Ask each for the service they depend on, the harm caused by failure, evidence of their requirement and how quickly it can change. Mark whether the source is binding, negotiated or aspirational. A stakeholder’s influence and the validity of a claim are separate questions.

Use PESTLE to scan political, economic, social, technological, legal and environmental changes. Translate each relevant change into demand, a dependency or a constraint. Add an internal assessment of competence, culture, funding and information. In SWOT, a shortage of trained staff is internal, while withdrawal of an external qualification route is a threat. Assign a decision owner, an escalation threshold and a monitoring date.

A rescue workshop takes on a second district. The district wants identical turnaround. Operations forecasts more evening arrivals while payroll permits no new shift. Compare pooled stock, service scheduling and external cover against the evening requirement. Have the service owner approve the trade-off and the workshop report queue age by shift. ISO/TC 251’s 2024 overview §4.5 helps frame decision criteria. The tools above are examples.

*IAM Syllabi v2.0 · 2.01 · p. 6*

**Which new evidence would make an annual capacity review inadequate?**

<details><summary>Check your reasoning</summary>

A confirmed closure of the shared test facility before the next review. It changes available capacity sooner than the planning cycle. Trigger an interim decision, identify affected users and test the temporary arrangement.

</details>

Determine the organizational context, service objectives, stakeholders, applicable obligations, asset scope and constraints. A policy sets principles and commitments; it should be aligned with corporate direction, authorized by leadership and communicated. Consider environmental, social, technological, economic and legal changes. Define which decisions need executive oversight and how they are escalated.

**Example** · A public transport operator links fleet investment to reliable service, affordability, emissions and safety.

**Exam trap** · Copying a generic policy from another organization without adapting it to context weakens alignment.

### 2.02 · Developing and evaluating policy (M2-L02)

#### Evaluate competing commitments and their consequences

*Certificate + Diploma · IAM Qualifications Syllabi v2.0, 2.02, p. 6*

A fleet owner wants to reduce environmental impacts. One draft policy commits to the earliest feasible replacement of inefficient vehicles. Another requires whole-life comparison of retention, retrofit and replacement, subject to service and environmental limits. Agree how drafts will be judged before anyone scores them. First check binding obligations and consistency with corporate direction. Then test clarity, feasibility, fairness, evidence needs and authority for exceptions.

Operations supplies duty cycles. Finance supplies cost and funding assumptions. Ask an independent specialist to challenge emissions boundaries and a supplier to demonstrate supportability. Record uncertainty and conflicts of interest. Consult operators, users and neighbouring communities about transition effects. Document which feedback changed the draft and why other suggestions were rejected.

Leadership can adopt a principle of reducing whole-life impact while preserving the agreed service. Strategy then explains which asset groups to address first, what capability to develop, what resources to seek and when to review results. Evaluate policy through decisions and exceptions. Evaluate strategy through resulting impacts relative to the baseline. Une règle peut être suivie sans produire le résultat attendu.

**Every renewal complied with the new policy, but fleet emissions rose. Should the policy be withdrawn?**

<details><summary>Check your reasoning</summary>

Separate growth in vehicle use from emissions per unit of service. Check whether the indicator boundary matches the original aim. Examine option assumptions and actual duty. A binding absolute limit still matters even if intensity improves. Determine whether the shortfall lies in the commitment, the strategy, execution or new demand.

</details>

#### Test a policy by making two decisions with it

A policy sets direction and commitments. It guides recurring trade-offs across departments. An objective describes a result, a strategy explains the approach and a procedure gives instructions. Mixing these levels can force senior approval for minor changes or leave frontline staff without an escalation route.

Draft from purpose, scope, stakeholder obligations and other policies. Consult operations, finance, procurement and users. Ask two sites to apply the draft independently to a cheap offer that restricts support and a renewal that interrupts essential service. If interpretations conflict, clarify principles and delegated authority. Obtain approval, communicate in job-specific terms and check actual decisions after rollout.

Consider the principle “Preserve essential response capability throughout changes and evaluate alternatives over their useful lives.” The AMP can specify reserve capacity, the tender can request support evidence and a change board can check continuity. An annual savings target belongs in the objectives with explicit constraints. Review the policy after a major change in service or recurring exceptions.

*IAM Syllabi v2.0 · 2.02 · p. 6*

**Two sites signed the policy. One still buys solely on first cost. What evidence should the reviewer request?**

<details><summary>Check your reasoning</summary>

Trace a recent tender from the policy to evaluation criteria, scoring, delegated approval and exceptions. Determine whether translation, training, incentives or enforcement failed before revising the policy.

</details>

Define policy commitments, scope, decision principles, responsibilities and expectations for improvement. Gather evidence, consult relevant internal and external expertise, compare options and secure approval. Communicate how the policy changes daily decisions. Review effectiveness and suitability, particularly after changes in organizational purpose, obligations or risk.

**Example** · Finance, operations, safety and procurement agree criteria for lifecycle decisions and a process for exceptions.

**Exam trap** · A policy is not a detailed maintenance task plan.

### 2.03 · SAMP and strategic objectives (M2-L03)

#### Build a service gap from two forecasts

*Certificate + Diploma · IAM Qualifications Syllabi v2.0, 2.03, p. 7*

A repair centre currently completes 100 standard jobs per week against demand of 90. Its policy promises timely access across districts. Users expect Saturday service next year and weekly demand may rise by 20%. Separately, condition assessments suggest achievable capacity could decline by 10% as equipment deteriorates. The percentages apply to different baselines.

Forecast demand is 90 × 1.20 = 108 jobs. Forecast capacity is 100 × 0.90 = 90 jobs. The gap is 18 jobs each week. With no deterioration, the gap would still be eight. With flat demand and deterioration, capacity would exactly match weekly volume, leaving no margin for disruption. Model the Saturday peak separately because aggregate capacity may conceal an access problem.

A fixed site footprint is a constraint under the present assumptions. A possible future loss of the only specialist is a strategic risk. Analyse local requirements, staff availability, energy cost trends and community impacts before comparing refurbishment, extended hours and external support. Ask users and workforce representatives to test the proposed service pattern. Include competence development, monitoring and a trigger for changing direction in the strategic asset management plan. Ne confonds pas prévision de demande et prévision de capacité.

**A refurbishment restores the original 100 jobs. What requirement should the strategy still address?**

<details><summary>Check your reasoning</summary>

Provide at least eight more weekly jobs at forecast demand, with an explicit Saturday arrangement. Validate the margin needed for variability and interruptions. Avoid counting restoration to 100 as expansion beyond the original baseline.

</details>

#### Translate policy through the SAMP into a portfolio choice

The strategic asset management plan explains how organisational objectives become asset management objectives and how the organisation will develop the arrangements to deliver them. The 2024 ISO/TC 251 overview discusses the SAMP under §6.2.1. A tactical plan makes the selected actions, timing, resources and owners explicit.

For a commitment to maintain emergency coverage through growth, establish a demand range, required simultaneous capacity and current gap. Compare acquisition, shared resources and improved turnaround. Include the capability to manage the new fleet, such as competence and information stewardship. Translate the selected approach into budgets and asset-group plans.

*IAM Syllabi v2.0 · 2.03 · p. 6–7 · Anatomy §7.5.3*

**A strategy lists only replacement dates. What is missing?**

<details><summary>Check your reasoning</summary>

Explain what service the dates protect, why the option was chosen, what dependencies must be funded and what evidence triggers review.

</details>

The SAMP explains how organizational objectives are translated into asset management objectives and the approach for achieving them. Assess current and forecast asset condition, demand, capability, resources, risks and constraints. Define service targets, priorities, decision criteria, capabilities and long-term investment needs. Ensure traceability to corporate strategy and align across asset portfolios.

**Example** · A five-year strategy specifies fleet readiness targets, data capability, renewal priorities, budget and accountable owners.

**Exam trap** · Do not confuse a strategic plan with a tactical schedule or a software implementation project.

### 2.04 · Portfolio planning and funding (M2-L04)

#### Build the business plan behind a portfolio strategy

*Certificate + Diploma · IAM Qualifications Syllabi v2.0, 2.04, p. 7*

A regional service must protect critical response capability while demand grows. The vehicle strategy proposes renewing two unsupported vehicles in year one. The workshop strategy adds a diagnostic station in year two. Operations must demonstrate a workable bridge between delivery and diagnostic readiness. Rank the consequences of deferral for each asset group and test the combined outage calendar with the service owner.

Use illustrative budget categories agreed with finance. Two vehicles at 45,000 each require 90,000 capital expenditure in year one. External support of 600 per vehicle per month for twelve months adds 2 × 600 × 12 = 14,400 operating expenditure. In year two the station requires 30,000 capital expenditure plus 4,000 for training and 6,000 for annual support, both treated here as operating expenditure. Year-one cash demand is 104,400, year two is 40,000. The sum of 144,400 covers these two years only. A whole-life comparison must also allow for later running costs, renewals, disposal, residual value and timing.

Before submitting the business plan, commission market checks on lead times and alternative support. Ask internal engineers and external specialists to test compatibility. Check changes in obligations, environmental conditions, affordability and local access. Specify the data exchange between workshops. Bring the two managers together to rehearse decisions when the station slips. Track required cover, actual downtime, expenditure and forecast completion at each review. Revise the programme if the original service case no longer holds. Distingue l’autorisation financière de la capacité de mise en œuvre.

**The station is delayed three months. Support continues at the same price and all other costs are unchanged. What changes?**

<details><summary>Check your reasoning</summary>

Allow three additional months for both vehicles, or 2 × 600 × 3 = 3,600. Year-two cash demand becomes 43,600. Check the supplier extension and whether the interim route still protects response times. Escalate both the funding change and any uncovered service risk.

</details>

#### Build a plan that fits the people as well as the budget

An asset management plan translates objectives into work, money, people and evidence of results. Start with the asset population and service forecast. Establish the baseline condition, performance, risks and expected trend under existing arrangements. Compare intervention options, including the consequences of deferral. Record uncertainty, funding sources, deliverables and who owns the benefit.

Test feasibility period by period. Two overhauls need 36 and 28 specialist hours this week. Three specialists offer 24 hours each, of which 16 hours in total are protected for breakdowns. Available work time is 3 × 24 − 16 = 56 hours. Demand is 64 hours. A fully funded programme still lacks eight specialist hours. Check work dependencies, outage windows and credentials before levelling the schedule.

Run the revised plan back through service and risk constraints. A move to next week may exceed an allowed inspection date or occupy the only standby unit. Obtain approval for a feasible option and define a trigger for replanning. Send the authorised work package to delivery and return actual hours, findings and residual exposure to the next forecast.

*IAM Syllabi v2.0 · 2.04 · p. 7*

**A manager proposes eight hours of unqualified labour. Does the revised schedule balance?**

<details><summary>Check your reasoning</summary>

Only if eight hours of tasks can legitimately be separated, delegated and supervised within capacity. Otherwise secure qualified cover or revise the scope and timing under the correct authority.

</details>

Translate strategic outcomes into asset group strategies and prioritized interventions. Forecast demand, work volumes, CAPEX, OPEX, skills, spare parts and outage windows. Use criticality, whole-life value and risk to allocate limited resources. Test feasibility against budget and dependencies. Establish baselines, owners, milestones and a review process; adjust when assumptions change.

**Example** · Schedule replacement of obsolete breathing equipment while reserving enough serviceable units and funding for the transition.

**Exam trap** · A technically optimal plan may be undeliverable if resources or outage windows are ignored.

### 2.05 · Asset management plans and communication (M2-L05)

#### Test whether the plan reached the people who must deliver it

*Certificate + Diploma · IAM Qualifications Syllabi v2.0, 2.05, p. 7*

A service has frequent repeat failures on one supported equipment family. Its asset-group strategy favours refurbishment because the failure mechanism is understood and replacement would introduce a new training burden. A local decision rule sends units outside the approved condition envelope for engineering review. Explain the evidence behind that rule, who can amend it and the limits of its use.

The asset management plan proposes eight refurbishments in two batches of four. Each needs three specialist hours plus one independent acceptance hour. Reserve 24 specialist hours and eight acceptance hours across the programme. For each batch secure access, four material kits, a temporary reserve, a qualified reviewer and any contracted tests. Specify the record, identity and performance evidence required for acceptance. Give dispatch the restricted-unit list, procurement the delivery dates and suppliers the acceptance arrangements.

Monitor the number accepted against the plan, repeat failures per operating hour and the service lost during work. Test planning accuracy by comparing actual and estimated hours. Test communication by asking the next shift to identify affected assets, the current plan version and the change authority. Record discrepancies, fix their cause and repeat the check. La diffusion du plan ne démontre ni sa compréhension ni son exécution.

**The first four jobs took 16 specialist hours instead of 12. What should the planner do before the second batch?**

<details><summary>Check your reasoning</summary>

Check whether a one-off setup or recurring work caused the difference. If the overrun recurs, allow 16 more hours for the second batch. The forecast total becomes 32 specialist hours, eight over the original plan. Recheck reviewer availability, reserve cover and costs, approve changes and verify that affected parties use the revised schedule.

</details>

#### Communicate a plan without losing its assumptions

A plan must connect targets to packages of work, responsible people, resources, timing, constraints and measures. Identify approved commitments, provisional options and unfunded exposure separately. Keep a version, owner, review date and change authority.

The board needs decisions and residual risk. The planner needs outage dates, labour and materials. The operating team needs restrictions and a recovery route. Publish consistent views from the same controlled plan. Ask each group to explain the next action under an exception.

*IAM Syllabi v2.0 · 2.05 · p. 7 · Anatomy §7.5.4*

**An outage moves by one week. Who needs more than a calendar notification?**

<details><summary>Check your reasoning</summary>

Anyone whose service cover, inspection deadline, supplier booking, staffing or linked work changes. Recheck feasibility and propagate the authorised revision to operational records.

</details>

An AMP defines what interventions are required, when, by whom, using which resources, and how performance will be evaluated. It may cover individual assets, systems or portfolios. Specify scope, service objectives, current condition, alternatives, costs, risks, responsibilities, schedules and review triggers. Communicate approved changes to all affected parties, including suppliers.

**Example** · An AMP for a fleet includes annual tests, overhaul programmes, stock, replacement dates, approved resources and readiness KPIs.

**Exam trap** · An unfunded list of desired projects is not a credible delivery plan.

### 2.01 · Context analysis and governance design (M2-D01)

**Context analysis**

Identify affected parties, evidence of each requirement, decision rights and change triggers. Include communities with low formal power. A preference can shape an option without displacing an obligation.

Sépare obligation et attente.

IAM Syllabi v2.0 pp. 6–7, topic 2.01

Make the scope explicit: services, asset classes, lifecycle activities, locations, outsourced processes and interfaces. An internal context review examines capability, organizational structure, skills, funding, asset condition and information. An external review covers changing demand, regulation, markets, technology, climate and community expectations. A stakeholder matrix records needs, influence, constraints and consultation method; not every preference is a binding requirement. Translate mandatory obligations into controls and other needs into decision criteria or service targets. Governance assigns who can approve expenditure, accept residual risk, change technical standards and escalate conflicts. Document interfaces outside scope rather than pretending they do not affect the service.

**Example** · A service outsources cylinder testing but depends on a sole laboratory. Its asset system scope should still address procurement, acceptance, continuity and evidence interfaces even though the laboratory is outside organizational control.

**Exam trap** · Scope is not the same as an inventory of everything owned; it defines the management-system boundaries and relevant interfaces.

**A regulator, a finance team and a service user disagree about priorities. Build a context review.**

<details><summary>Compare your answer</summary>

Record each requirement, its source, whether binding, the affected service and the person who resolves conflicts. Separate constraints from preferences. Translate changes in demand, funding and environmental conditions into planning assumptions with review triggers. A stakeholder influence grid helps plan engagement but cannot override a binding constraint.

</details>

### 2.02 · Developing and evaluating an effective policy (M2-D02)

**Policy evaluation**

Apply the same difficult case to both drafts. Ask local and corporate decision makers to explain who acts, which evidence matters and who can authorise a departure. Compare the answers and resolve contradictions.

Un cas limite révèle les contradictions.

IAM Syllabi v2.0 pp. 6–7, topic 2.02

A policy sets direction and decision principles, not the detailed work programme. Draft it from purpose, stakeholder expectations and material risks. A useful policy defines how the organization will balance value, performance, cost and uncertainty; comply with applicable obligations; govern decisions; and improve capability. Consult finance, technical teams, operations, safety and relevant external parties. Compare candidate approaches against corporate aims, feasibility and impacts. Leadership approves, communicates and provides resources. Evaluate whether managers actually use the policy in asset decisions, whether staff understand escalation and whether conflicting incentives undermine it. Revise when strategy or context changes. Keep version, owner, approval date and communication records.

**Example** · An approved policy says all renewal decisions will compare alternatives over a common service horizon. An audit samples five replacement decisions; four only compare purchase price. The policy is present but is not effectively implemented. Investigate criteria, training and approval controls.

**Exam trap** · Do not confuse an aspirational statement, a measurable objective and an implementation plan.

**Rewrite “replace every unit after seven years” as policy and implementation.**

<details><summary>Compare your answer</summary>

Policy should state how the organisation protects service, considers whole-life consequences and assigns accountability for justified decisions. A technical strategy can set an evidence-based replacement rule for one asset family, subject to mandatory limits. An annual plan identifies units, budget and timing. Test the separation by asking what must change when a new technology arrives.

</details>

### 2.03 · SAMP and asset-group strategy (M2-D03)

**Strategic direction**

Translate organisational objectives into asset management objectives and explain the approach to achieving them. Test strategic alternatives against demand, constraints and uncertainty. This sits above individual work packages.

Le SAMP explique les choix structurants.

IAM Syllabi v2.0 pp. 6–7, topic 2.03

Build a strategic asset management plan from a service and capability baseline. Define measurable objectives, assumptions about demand and condition, major strategic choices and how the organization will achieve them. A multi-year SAMP can combine interventions on assets with improvements to the management system: data quality, competence, funding and assurance. Develop differentiated strategies for asset groups based on criticality, degradation and service needs; a uniform replacement age is seldom sufficient. Record constraints, risk appetite, decision rules, governance and long-term resource implications. Link strategic choices to asset plans and monitor whether results support corporate objectives. ISO 55001:2024 explicitly addresses the SAMP; consult clause 6.2.1 using an authorized copy.

**Example** · A fictional fleet strategy prioritizes modernization of unsupported critical units, standardizes spare families where justified, and improves the asset register. Its objective is 97% defined readiness by year three, while preserving required inspections and approved risk boundaries.

**Exam trap** · The SAMP explains the route to objectives. It is not simply a consolidated list of annual maintenance orders.

#### From policy to executable decisions

Begin with a service promise. Translate it into an objective for the asset portfolio, identify the decision to be made and define who can make it. For example, a response service needs five deployable units at each of two sites. A fleet total of ten is necessary but may fail as soon as one unit enters maintenance.

Section 4.5 addresses how decisions create value. Define constraints, decision criteria, method and authority. Treating consequences of losing a shared workshop and exploiting an opportunity to share diagnostics require different actions. The 2024 structure distinguishes actions addressing risks and opportunities. Compare the chosen direction with a feasible alternative and document why the trade-off fits the organisation.

The SAMP links the corporate objective to the approach for managing assets. A portfolio strategy might provide cross-cover subject to response time. An AMP then identifies capacity checks, transfer arrangements, resource owners, budgets and milestones. A work order instructs a specific task. Trace the reverse path from actual results back to a reconsidered assumption.

**Where does the assumption that a neighbouring site can provide cover belong, and how should it be tested?**

<details><summary>Compare your answer</summary>

Record the dependency in strategic planning, translate it to an operational agreement and exercise it at a credible peak. If transfer time breaks the service promise, reopen the option decision. Closing a transfer work order cannot repair that assumption.

</details>

ISO/TC 251 overview of ISO 55001:2024 §§4.5, 6.1.2, 6.1.3, 6.2.1

**Demand will rise by 20% within three years. Trace this into a strategic asset management plan.**

<details><summary>Compare your answer</summary>

Model demand by place and peak period. Compare the resulting service requirement with sustainable capability after downtime and constraints. Test demand management, shared services, improved productivity and expansion. The SAMP should explain the preferred direction, trade-offs, resources and how progress will be assessed. Individual asset plans then carry activities and dates.

</details>

### 2.04 · Feasibility and integrated portfolio planning (M2-D04)

**Portfolio feasibility**

Phase capital cash needs, recurring costs, resource demand and expected benefits together. Test the effect of delaying one programme on later work and risk. Financing and competent labour are separate constraints.

Consolide les besoins année par année.

IAM Syllabi v2.0 pp. 6–7, topic 2.04

Use a rolling multi-year plan combining renewal, preventive maintenance, improvement and operating resources. Start with mandatory constraints and committed projects. Estimate volumes, unit costs, work duration, competence, spares and outage needs. Identify dependencies and bottlenecks before approving work. Financial budgets and delivery capacity are separate constraints: money cannot create an authorized specialist instantly. Rank feasible projects using service contribution, risk reduction and economics, and examine consequences of deferral. Test alternative budgets and demand scenarios; document who approves changes and risk acceptance. Establish milestones, forecast outturn and update the portfolio when assumptions change.

**Example** · A workshop has 400 effective specialist hours next month. Required safety tests need 240 hours and two discretionary improvements need 120 and 100. All three require 460 hours. Protect mandatory work, compare improvement value and consider authorized capacity or deferral.

**Exam trap** · A plan that is within budget can still be physically impossible to deliver.

**Three projects each require 40 specialist days. Two also need the same outage. You have 100 days. Can all proceed this year?**

<details><summary>Compare your answer</summary>

The total shortfall is 20 days before considering calendars. Build a time-phased load chart and model concurrent access limits. Protect mandatory deliverables first, then compare deferral consequences, additional competent resources and resequencing. More funding alone cannot create a missed outage window.

</details>

### 2.05 · Writing and communicating an actionable AMP (M2-D05)

**AMP communication**

Issue work packages, resource estimates, milestones and outcome measures to the people responsible. Trace one package back to strategy and ask the recipient to explain the escalation route.

Le plan doit pouvoir être exécuté et contrôlé.

IAM Syllabi v2.0 pp. 6–7, topic 2.05

An asset management plan should be usable by its delivery teams. Include asset or system scope, current performance and condition, objectives, prioritized interventions, cost and resource estimates, schedule, dependencies, risks, responsibilities, acceptance criteria and review triggers. Assign an accountable plan owner and named delivery owners. Define how progress and actual outcomes are measured, and how changes are controlled. Communicate the baseline and its impacts to operations, finance, procurement, suppliers and affected users; provide role-specific work packages rather than broadcasting a single document. Review planned versus actual volumes, costs, risks and service results, and update the plan using evidence.

**Example** · A renewal AMP specifies six units to replace, outage windows, required handover records, approved budget, competent acceptance personnel and a readiness baseline. It includes a review if vendor lead time exceeds the agreed contingency.

**Exam trap** · A budget line alone is not an AMP; it does not define the required result, responsibilities or evidence.

**A plan says “improve reliability this year”. Make it executable.**

<details><summary>Compare your answer</summary>

Define failure and exposure, establish a baseline and agree a target. For example, reduce repeat stoppages from 8 to 5 per 1,000 operating hours by Q4 while holding service coverage. Name the accountable manager, work packages, dependencies, resources, verification method and escalation point. Give technicians a task view and management a forecast from the same plan.

</details>

### Build a SAMP and AMP

**A service must sustain 95% readiness over the next five years. Its assets are ageing, data quality is poor, and funding is limited. Produce a policy commitment, two measurable objectives, an asset group strategy, a one-year AMP and a review schedule.**

<details><summary>Compare your answer</summary>

Policy: manage lifecycle decisions to achieve safe, reliable service within approved risk and funding limits. Objectives: meet 95% defined readiness monthly and verify required critical asset records by year end (example targets). Strategy: risk-based renewal, data governance and maintenance capacity. AMP: inventory validation in Q1, risk-ranked inspections and backlog clearance, approved renewal business cases, named owners, budget, skills and quarterly review. Define KPI populations and escalation for shortfalls. A SAMP connects organizational aims to objectives and approach; an AMP details deliverable work.

</details>

## M3 · Asset Life Cycle Decisions and Activities

### 3.01 · Lifecycle decision framework (M3-L01)

#### Follow one design decision through to retirement

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 3.01, p. 8 · fictional depot*

A depot needs to restore equipment between shifts. The strategic choice is whether to add its own washing capacity, share another depot or change the turnaround arrangement. Establish who needs the service, when, the peak backlog and the time without a usable reserve that the service can tolerate. A private operator might lose orders during delay. A public service may have to maintain coverage regardless of revenue. Both need an explicit measure of the outcome.

Suppose the proposed washer fits the room but its drive cannot be removed through the installed doorway. Follow the consequences forward. The design restricts repair access, the procurement contract omits lifting provision, installation blocks a shared corridor, and every major repair may now require a long stoppage. Ask for the removal path, isolation interfaces and maintenance access to be demonstrated at design review and checked again after installation. Include temporary cover and future removal costs in the comparison.

During operation compare actual cycles, repeat faults and turnaround with the design assumptions. Repair restores a particular failure. Refurbishment can restore several degraded functions and may extend useful service if obsolescence is also addressed. Compare both against replacement, including the period when capacity is unavailable. Before withdrawal, qualify the replacement service, identify any remaining dependencies, plan accountable disposal and use the measured cost of removal in the next specification.

Le fil conducteur est la conséquence différée. Une économie au montage peut immobiliser le service lors de chaque réparation.

**A wider doorway adds CHF 6,000 now. Each future drive exchange then avoids CHF 2,500 in access costs. At zero discount with equal service and no other differences, when does the wider doorway cost less?**

<details><summary>Check your reasoning</summary>

Let n be the number of exchanges. The extra cost is 6,000 − 2,500n. Equality occurs at n = 6,000 ÷ 2,500 = 2.4. Two exchanges leave CHF 1,000 extra cost. Three save CHF 1,500. Before relying on that threshold, test whether the original design even meets the maximum outage and whether later savings require discounting.

</details>

#### Separate feasibility from preference

Start with the problem, decision authority and baseline. Define hard constraints first. Then agree criteria and how gains on one dimension can offset losses on another. Screening avoids recommending an unacceptable option purely because it is cheap.

For a second depot, consider demand management and sharing before construction. Compare only options meeting required response and access conditions. Record the reason each excluded option failed so new evidence can reopen it. Test uncertainty in the preferred option against the strongest feasible alternative.

*IAM Syllabi v2.0 · 3.01 · p. 8 · Anatomy §7.6*

**Should an option with an unverified mandatory feature be assigned a neutral score?**

<details><summary>Check your reasoning</summary>

Flag it as unresolved. Specify the evidence and deadline for qualification before treating it as feasible.

</details>

Start with the service need. Compare do-nothing, repair, upgrade, replacement, alternative technology and changes in service delivery. Apply mandatory constraints, risk assessment, financial appraisal and stakeholder criteria consistently. Record decision rationale, uncertainty, approvals and review dates. Decisions at different stages influence one another; a cheaper design may cause costly operational access problems.

**Example** · Choose between adding a new compressor, refurbishing existing equipment or sharing capacity with another facility.

**Exam trap** · Sunk costs should not justify an otherwise poor future decision.

### 3.02 · Needs, specifications and business case (M3-L02)

#### From a capacity gap to authorised handover

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 3.02, p. 8 · acquisition case*

At a fictional service centre the approved strategy requires local turnaround during peak demand. Dated demand records show 72 returns in the busiest two hours. An existing station processes 24 an hour. At that rate it completes 48, leaving 24. A second station is one response. Compare it with redeploying staff, changing arrival slots or contracting a service. Confirm the latest user volumes, tolerated waiting time and interface versions with named owners before freezing requirements.

Translate the gap into acceptance criteria. The additional average rate required is 24 ÷ 2 = 12 returns per hour if arrivals are even and both stations are continuously usable. Simulate actual bursts and exceptions before accepting that as capacity. Record accepted returns per staffed hour, erroneous associations per return, hours lost during changeover and lifetime support cost per accepted return. A fast process that links records to the wrong asset fails its purpose.

For the investment case, cost each option over the same period. Show the cost of parallel operation, remaining integration risk and who receives the benefit. Compare the project with competing uses of the same installation team, applying mandatory commitments first. Check physical layout, utilities, maintainability and system compatibility with maintainers and the installer. To protect current service, agree an outage window, temporary capacity, stop criteria and authority to revert.

At commissioning, verify installed configuration against the approved revision. Witness representative peak, fault and recovery trials. Store identification, test conditions, results, open defects, owner, due dates, training, spare provision and formal acceptance. Confirm planned maintenance starts at the right event. La réception technique et la décision d’exploiter ont chacune besoin de preuves.

**A new station passes its rate test. During migration, two asset identities are interchanged and the night shift cannot correct them. What should the acceptance lead do?**

<details><summary>Check your reasoning</summary>

Record the failed identity and recovery requirements against the installed version. Keep affected transactions under controlled arrangements, assess the scope of incorrect records and use the agreed fallback. Correct the interface and handover instructions, then repeat end-to-end trials with the night team. A throughput pass alone cannot close those exceptions.

</details>

#### Follow a requirement through the whole system

*GFMAM Landscape v3.0, §6.1, pp. 70–71*

A concept of operations explains who will use a system, in which conditions, to achieve which outcome. Decompose that requirement into functions and interfaces. Include manual decisions, information, data standards, maintenance, recovery and eventual withdrawal. Verification and validation should be planned while requirements can still be changed cheaply.

A new return station must preserve equipment identity during a network interruption. The scanner must read a valid identifier, the application must retain one event per intended return and the interface must reconcile delayed events. A supervisor must have an authorised route for disputed items. Assign an owner and acceptance evidence to each interface.

Test a valid return, an unknown identifier, repeated transmission, an interruption and a change of shift. Trace each observation back to the original requirement. Keep unresolved exceptions with the decision maker, not buried in a component report.

**The interface test succeeds but staff cannot distinguish a retry from a new return. Is the service ready?**

<details><summary>Check your reasoning</summary>

The component met a technical requirement, but the intended operation has an unresolved ambiguity. Revisit event identity, user feedback and recovery, then repeat an end-to-end trial.

</details>

#### Write a functional requirement that can be tested

Systems engineering connects a stakeholder need to system functions, subsystem requirements and verification. Verification asks whether the delivered item meets the specification. Validation asks whether it serves the intended use in its actual environment.

A kiosk must record equipment return during shift change. Define the transaction, user role, peak arrival pattern, acceptable delays and offline exception path. Trace each requirement to an acceptance test and operational owner. Include interfaces and failure modes, not just normal operation.

*IAM Syllabi v2.0 · 3.02 · p. 8 · Anatomy §§7.7.1–2*

**A scanner reads every tag in the laboratory but the queue grows at handover. Which evidence is missing?**

<details><summary>Check your reasoning</summary>

Validate end-to-end performance with representative users, authentication delays and peak traffic. The component test does not establish operational throughput.

</details>

Gather service needs, forecast demand and define functional requirements and performance measures before selecting technology. Specify capacity, availability, safety, maintainability, compatibility, environmental performance and handover data. Build a business case comparing options, benefits, costs and risks, including commissioning disruption. Define acceptance tests and an operational readiness checklist.

**Example** · For a test bench, specify compatible devices, throughput, calibration, training, data export and validated acceptance tests.

**Exam trap** · Specifying a brand before identifying needs can restrict alternatives unnecessarily.

### 3.03 · Procurement and design requirements (M3-L03)

#### Judge the buying method before scoring the supplier

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 3.03, pp. 8–9 · illustrative procurement*

A procurement policy rewards low purchase cost. Recent installations require specialist visits for routine adjustments. Review the policy with users, buyers and maintainers. Define measurable objectives for restoration time, support availability, access, installation disruption and exit rights. Check the applicable procurement rules, funding conditions, mandated sources and any authorised framework restrictions with the responsible function. Separate imposed conditions from terms open to negotiation.

Survey the market before choosing a route. Separate lots can admit specialist firms but leave the buyer responsible for integration. One integrated package can simplify accountability but reduce competition or access to technical knowledge. Test supplier capacity, alternative sources and the owner’s ability to manage the interfaces. Specify what the site supplies, including access dates, lifting capacity, competent labour, data connections and test resources.

Publish evaluation rules before offers. Screen binding conditions, record evidence, then score eligible alternatives on a common scale. Suppose higher is better and the pre-agreed weights are 60% for whole-life economy and 40% for support. A scores 90 and 60, giving 0.6 × 90 + 0.4 × 60 = 78. B scores 75 and 90, giving 45 + 36 = 81. Check that downtime has not been rewarded twice. A score measures the chosen preferences, not cash savings.

Use permitted clarification and negotiation channels to resolve exclusions, service credits, response clocks, warranties and data access. Preserve the decision record. After award compare promised with actual restoration times and unresolved defects. Feed recurring gaps back to procurement policy. Une clause de prise en charge rapide ne garantit pas une remise en service rapide.

**Bid B promises a call back within an hour. The mandatory requirement is restored capacity within four hours. Should the score of 81 decide the award?**

<details><summary>Check your reasoning</summary>

No. Acknowledgement starts the response, while restoration ends it. Obtain valid evidence of mobilisation, repair, testing and return to use through the permitted process. If B fails the required condition it cannot qualify on weighted preference alone. Retain the reason and evaluate the remaining eligible offers.

</details>

#### Decide what to buy, who designs it and who carries the interfaces

An output specification states what the service must achieve and how it will be accepted. A prescriptive specification fixes aspects of the solution. Use output requirements where suppliers can innovate and the buyer can measure performance. Retain justified interface constraints where interchangeability, competence or compatibility matters. Distinguish the procurement route from the pricing mechanism.

Compare separate design and build contracts, a single design-build responsibility and a longer service arrangement. Separate contracts give the owner more design control and interface work. Integration can concentrate responsibility while increasing dependency. A fixed price suits a well-defined scope. Reimbursable work needs transparent cost control when conditions are uncertain. Allocate a risk to a party able to influence it and monitor the residual exposure.

For a test bench, require demonstration of throughput, calibration records, fault recovery, safe access, spare availability and data export. Screen mandatory requirements before value scoring. Compare installation, training, support, energy, end-of-life and transition assumptions on one horizon. Verify at factory and again on site with actual interfaces. Specify defects resolution and access to records after contract exit.

*IAM Syllabi v2.0 · 3.03 · p. 8–9*

**The cheapest compliant bid excludes data export. Export is needed at contract end but was omitted from the tender. How should the team proceed?**

<details><summary>Check your reasoning</summary>

Escalate the omitted requirement through the authorised procurement process. Seek a fair, documented clarification or revise the competition as appropriate. Do not silently change the scoring after opening bids. Include the exit cost in the revised comparison.

</details>

Select an appropriate sourcing route considering value, competition, law, risk and complexity. Translate lifecycle requirements into tender criteria, evaluate suppliers consistently and document decisions. Contract for documentation, training, warranty, support and spares. Verify design feasibility and installation resources; monitor supplier performance.

**Example** · A tender evaluates price, service lead time, technical conformity, energy use and availability of approved spare parts.

**Exam trap** · Lowest compliant purchase price is not necessarily the best whole-life offer.

### 3.04 · Maintenance strategies and spares (M3-L04)

#### Choose where a spare must be and when the plan must change

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 3.04, pp. 8–9 · fictional process asset*

Start with the lost function. A circulation pump can still run while flow falls below the required duty. Trend flow against comparable load to detect the performance loss. To investigate suspected bearing deterioration, a specialist might compare vibration trends under repeatable conditions. The readings answer different questions. Specify the monitored condition, who interprets the trend, the performance limit, the permitted response and the evidence required after maintenance.

A warning is useful only if work can finish in time. Suppose the shortest credible warning is 12 days. In a conservative sequence allow five days to the next reading, one to decide, five for a central part and two for repair and verification. The total is 13 days, already one day late. Local stock reduces transfer to one day. The revised total is nine days, leaving three days for uncertainty. Confirm detection reliability and the actual range of logistics delays.

For each depot record compatible revisions, serviceable stock, issue authority, storage life, transport and replenishment ownership. Reserve critical parts for the correct jobs, return repairables to the repair loop and verify condition before counting them as serviceable. Test whether two concurrent breakdowns could exhaust shared stock. Track unavailable hours caused by shortages and parts written off unused.

Frequent failures after the same task justify reviewing the failure mechanism and repair quality. Compare restoring the unit, replacing an obsolete subsystem and retiring it. A life extension needs a technical basis, updated support arrangements, an approved period of use, monitoring and a stop criterion. Un stock physique peut être inutilisable si sa version ou son état ne convient pas.

**The locally held spare cuts transfer time, but the shortest verified warning falls to eight days. Does the revised plan still protect the service?**

<details><summary>Check your reasoning</summary>

Nine days now exceed the warning by one. Reassess the sampling interval and response process, establish alternative cover or redesign the intervention. Do not book the nominal stock saving as risk reduction until the revised timing and reliability have been demonstrated.

</details>

#### Choose a maintenance task from the failure behaviour

Begin with required function, functional failure and consequence. Time-based replacement needs an age-related mechanism for which renewal improves exposure. Condition monitoring needs a detectable warning and sufficient lead time for action. A hidden protective failure can justify a suitable functional check. Corrective maintenance may be acceptable when consequences and restoration are controlled.

For a detectable deterioration, compare the shortest credible warning interval with inspection spacing, decision delay, parts supply and repair. If the combined delay exceeds the warning available, improve detection, pre-position parts or redesign. Verify any binding requirements and obtain the appropriate technical authority before changing a plan.

*IAM Syllabi v2.0 · 3.04 · p. 8–9 · Anatomy §§7.7.3–5*

**A spare is cheap but replenishment takes six months. What determines whether to stock it?**

<details><summary>Check your reasoning</summary>

The service consequence, demand uncertainty, alternatives, storage life and recovery time. Price alone cannot capture exposure to a prolonged shortage.

</details>

Choose corrective, time-based preventive, condition-based or predictive maintenance based on failure consequences, failure characteristics, detectability and cost. Reliability-centred maintenance (RCM) starts from functions, functional failures and consequences. Stock critical parts according to demand, lead time and service risk; consider repairable rotables. Review actual failure and work data. Never override mandatory intervals without authorized justification.

**Example** · A replaceable seal may be stocked based on consumption while a critical proprietary regulator needs a contingency for long lead times.

**Exam trap** · More preventive tasks do not necessarily increase reliability; poorly designed maintenance can introduce failure.

### 3.05 · Renewal, rationalization and disposal (M3-L05)

#### Decide what can leave the fleet and prove the benefit

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 3.05, p. 9 · rationalisation case*

A network has three mobile testing units. Demand requires two in service. Selling one looks attractive until a separate refurbishment project withdraws a second unit for six weeks. Test the proposal on the combined project calendar. During overlap, three minus one sold minus one withdrawn leaves only one usable unit. Ask whether the service minimum is binding, whether qualified cover can arrive in time and whether a shared spare is compatible.

Compare postponing sale, life extension, hired cover and permanent renewal. Define the baseline and include avoided fixed costs, lost resale proceeds from waiting, mobilisation costs, failure exposure and parts commitments. Where temporary extension is feasible, record the assessed condition, work needed, authority, revised review date and withdrawal trigger. Avoid ordering a full replenishment batch for assets leaving service while preserving support for those retained.

Define the withdrawal project with a service owner, dependencies and a handover test. After authorised decommissioning, distinguish stopping use from final transfer or disposal. Verify ownership and restrictions, assess reuse and waste routes, protect sensitive records, disclose known limitations to recipients and document destination through an appropriate provider. Check the applicable local obligations with competent staff. Reconcile physical identifiers, EAM status, stores and finance entries.

After implementation compare actual net proceeds, hire, unserved requests, downtime and stock losses with the approved case at equivalent workload. Investigate unintended effects on other projects. Sortie du parc, mise hors service et cession peuvent relever de décisions séparées.

**Selling now yields CHF 12,000. Waiting six weeks yields CHF 11,000 and costs CHF 600 in holding costs. Verified equivalent cover during those six weeks costs CHF 2,400 if sold now. Ignore discounting. Which option is better financially?**

<details><summary>Check your reasoning</summary>

Selling now nets 12,000 − 2,400 = CHF 9,600. Waiting nets 11,000 − 600 = CHF 10,400. Waiting is ahead by CHF 800, assuming equal service, acceptable retained condition and no other cost differences. Revisit the decision if the refurbishment overruns.

</details>

#### Remove redundancy only after measuring the service lost

Rationalisation reduces excess capacity, duplication or complexity. Standardisation can reduce training and spares while increasing common-mode exposure. A low utilisation percentage can describe an essential reserve. Separate redundant service capability from an asset that appears idle in the work-order history.

Map demand peaks, geography, mobilisation time and dependencies. Establish what each unit contributes in normal work, planned outages and credible disruptions. Compare redeployment, shared pools, refurbishment, renewal and retirement. Include removal, restoration and transition costs. Test the proposal during a controlled period before selling irreversible capacity.

A fleet of twelve needs eight units on peak days. Two may be unavailable for overhaul and one is required for contingency. Twelve − eight − two − one leaves one potential release. If one of the remaining units cannot serve a remote site in time, that apparent surplus may disappear. After implementation compare actual response, emergency hire and savings with the original case.

*IAM Syllabi v2.0 · 3.05 · p. 9*

**When can a fall in average utilisation justify retention?**

<details><summary>Check your reasoning</summary>

When additional capacity protects a service requirement under peak or disrupted conditions. Show the marginal impact of removal and compare equivalent alternatives such as qualified mutual aid.

</details>

Review service capacity, condition, compliance, obsolescence, future demand and alternatives. Rationalization may consolidate or remove redundant assets; verify system-level dependencies and contingency capacity. Plan decommissioning, safe isolation, environmental handling, records and financial derecognition. Review realized benefits after the project.

**Example** · Retiring obsolete equipment may require compatible replacements, operator retraining and certified waste processing.

**Exam trap** · Age alone does not determine replacement priority; an old asset can remain suitable if risk and performance are acceptable.

### 3.06 · Operations and work management (M3-L06)

#### Replan urgent work without hiding the displaced risk

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 3.06, p. 9 · work management case*

The operations strategy protects morning availability. The maintenance plan requires a workshop outage while another project needs the same contractor. Build a single implementation calendar. Check access conditions, working-time constraints, disruption to neighbours, environmental commitments and contractor rates. Translate relevant changes into dates, resources and acceptance criteria. A recurring conflict may justify changing the operating model or the refurbishment sequence.

In an illustrative HxGN EAM workflow, record the request, verify the affected asset and failure consequence, then check whether an approved job plan is suitable. A planner estimates hours by competence and reserves materials. The scheduler confirms actual people, access and authorisation before commitment. Technical checks, operational handback and cost completion provide different evidence. Local status names can vary.

Suppose the weekly limit is 80 specialist hours. Ready planned work takes 70 hours. An urgent failure needs 18 hours, leaving a gap of 70 + 18 − 80 = 8 hours. Compare authorised extra capacity, a changed sequence and deferral of genuinely lower-risk work. Name the person accepting each exception, record the revised due date and advise the users affected. Do not assume hours from another trade are interchangeable.

Review actual time, restoration quality, repeat faults, readiness failures and risk remaining in the backlog. Keep the original commitment visible. If recurring emergencies consume the same skill every week, review staffing and the failure-prevention strategy. Une intervention urgente déplace parfois le risque vers un autre équipement.

**Can a planner clear the eight-hour gap by moving a routine ten-hour job if it is the only task that can be moved?**

<details><summary>Check your reasoning</summary>

The arithmetic leaves 70 − 10 + 18 = 78 hours and a margin of two. Confirm the task is truly deferrable, check its deadline and dependencies, confirm the specialist is available at the right times and obtain the necessary authority. A weekly total alone cannot demonstrate a feasible sequence.

</details>

#### Design a shutdown strategy before scheduling individual tasks

*IAM Anatomy v4, §7.5.5, pp. 65–66*

An outage strategy chooses when to give up a service, for how long and for what work. Combining interventions saves repeated preparation and return-to-service time. A long outage also concentrates risk and can exceed the duration of alternative cover. Frequent short windows create repeated transitions, mobilisation and exposure to restart problems.

In one workshop, each planned shutdown needs two hours to prepare and one to verify restoration. Two jobs need four and five hours in sequence. Two separate shutdowns take (2+4+1) + (2+5+1) = 15 hours in total. Combining them takes 2+4+5+1 = 12 hours. The saving is three hours. If alternative cover lasts only eight continuous hours, the single window is infeasible. The separate windows last seven and eight hours and still need an overrun plan.

Challenge the critical path and the availability of specialists, spares, interfaces and shared access. Freeze the authorised scope, establish who can accept emergent work, and decide the latest time to revert or activate cover. Reserve time for independent checks and formal handback. Capture actual duration, emergent work and restart defects for the next window.

**A contractor offers to run both jobs in parallel and forecasts eight hours. What must be demonstrated?**

<details><summary>Check your reasoning</summary>

The arithmetic is 2 + max(4,5) + 1 = 8. Require evidence that people, access and system dependencies permit simultaneous work and that fallback is credible. The plan has zero time margin.

</details>

#### Plan the job, then protect the schedule

Planning defines the work, method, people, materials, access and acceptance evidence. Scheduling assigns executable work to time and resources. A backlog includes requests in different states. Separate work awaiting scope, materials, approval or access from work ready to schedule.

For a fictional work order, confirm the equipment ID and task revision, reserve materials, verify authority and agree the outage. After execution record findings, actual effort, parts, completion evidence and follow-up. Review repeat work and update planning assumptions. Never infer service release solely from administrative closure.

*IAM Syllabi v2.0 · 3.06 · p. 9–10 · Anatomy §7.7.5*

**A planned task is repeatedly carried forward because the part is missing. What measure would expose this?**

<details><summary>Check your reasoning</summary>

Track time waiting for materials and readiness before schedule commitment. Report overdue critical work independently, so removing jobs from the schedule cannot improve the perceived risk position.

</details>

Translate plans into executable jobs with scope, skills, tools, parts, permits, safety controls and expected duration. Prioritize backlog by risk and service effect; schedule around available resources and operational constraints. Manage emergent work through controlled reprioritization. Capture actual labour, parts, failure codes and test results; review work quality and effectiveness.

**Example** · A preventive maintenance work order includes a job plan, approved parts, acceptance evidence and a return-to-service decision.

**Exam trap** · Planning decides what and how; scheduling decides when and with whom. Closing incomplete jobs distorts KPIs.

### 3.07 · Whole-life cost model (M3-L07)

#### Turn actual unit costs into a better lifecycle forecast

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 3.07, p. 10 · cost review*

Define the decision the model must support. For equivalent service over a fixed horizon, present cost can rank feasible alternatives. If outputs differ, estimate the incremental benefits or show the service difference explicitly. A unit-cost model helps estimate recurrent tasks. A scenario model is useful where support withdrawal, energy prices or throughput can change several cost drivers together. Keep the accounting carrying amount separate from the current cost of replacement and the net proceeds expected at exit.

Reconcile EAM quantities with invoices, time sheets and the ledger. Interview the crew to identify access constraints absent from the job code. Twenty comparable tasks used 60 paid hours at CHF 50 and CHF 1,000 in parts. Labour is CHF 3,000. Total direct cost is CHF 4,000. The unit estimate is 4,000 ÷ 20 = CHF 200. For 90 comparable tasks the forecast is CHF 18,000 before overheads, disruption and other stages.

Construct a dated cash-flow schedule with visible inputs, units, ownership and version history. Verify a sample independently. A future requirement to recover waste could change both contractor prices and downtime. Consider service disruption to neighbours, emerging obligations, environmental effects and economic trends as separate assumptions. Ask which scenario would reverse the recommendation and whether risk remains tolerable.

When cost reviews reveal recurring access delays, give a named owner responsibility for trialling a different work package. Check actual time, defects and service impact, then update the estimate while preserving the original case. Le coût unitaire ne se transpose que si le travail reste comparable.

**Of the 90 forecast tasks, 30 now need two extra paid hours at CHF 50. What is the corrected direct cost and how should it be used?**

<details><summary>Check your reasoning</summary>

Extra hours are 30 × 2 = 60. The additional CHF 3,000 brings direct cost to CHF 21,000. Retain separate rates of CHF 200 and CHF 300 so that a different mix can be modelled. Verify the extra work was excluded from the reference sample and compare the revised cost with an access improvement.

</details>

#### Construct and challenge a lifecycle cost model

Define service, horizon, price basis and stakeholder boundary. Include design, purchase, transition, routine operation, failures, renewals, final recovery and residual value. Represent payments at their expected dates. State whether downtime is valued through lost margin, replacement service or a separate criterion.

A CHF 121 payment at the end of year two at 10% has present cost 121/(1.1 × 1.1) = 100. A simultaneous resale receipt of 24.20 reduces present cost by 20. The net present cost of these two flows is 80. Check signs and do not subtract a residual already credited in the quoted price.

*IAM Syllabi v2.0 · 3.07 · p. 10 · Anatomy §7.5.10*

**A model adds both lost sales and replacement hire while hire maintains all sales. What is wrong?**

<details><summary>Check your reasoning</summary>

The same interruption is being counted twice. Include hire plus only remaining incremental impacts relative to the reference case.

</details>

Build a cost model by lifecycle stage, including acquisition, installation, operation, labour, spares, downtime, renewals, disposal and residual value. Use consistent cost units and boundaries. Discount future cash flows; distinguish real rates with real cash flows from nominal rates with nominal cash flows. Test assumptions using sensitivity and scenarios; reconcile estimated and actual costs.

**Example** · An asset costs 20,000 now and 4,000 per year for five years; undiscounted cost is 40,000 before disposal or salvage.

**Exam trap** · Do not add accounting depreciation to the full purchase cash flow in a cash-flow model.

### 3.01 · Decision criteria throughout the life cycle (M3-D01)

**Option screening**

Test all hard constraints before assigning preference scores. An option failing a binding condition cannot regain feasibility by winning points elsewhere. Record what evidence would permit reconsideration.

Les contraintes éliminatoires précèdent le classement.

IAM Syllabi v2.0 pp. 8–10, topic 3.01

For any asset decision, define the required function, feasible options, evaluation boundary, decision owner and decision deadline. Check mandatory performance, compliance and risk criteria before scoring options. Compare retain, repair, refurbish, replace, share or change the service model. Use forward costs and benefits rather than defending sunk investment. At each lifecycle gate, test whether evidence justifies the next commitment. A condition assessment is evidence for a decision, not the decision itself. Consider system dependencies, obsolescence, future demand and transition risk. Document rejected alternatives and triggers for review. Review early decisions after implementation so that assumptions improve over time.

**Example** · A ten-year-old unit has low book value but passes its required tests and has supported spares. A newer unit is unsupported and has high downtime. Age alone would rank the wrong candidate for replacement. Use service and risk evidence.

**Exam trap** · Remaining accounting life and remaining technical service life are not interchangeable.

**A design review favours the lowest construction cost. What decision rules should precede scoring?**

<details><summary>Compare your answer</summary>

Agree the service boundary and minimum requirements first. Reject infeasible options or return them for redesign. Compare feasible alternatives using incremental cash flows and explicit nonfinancial criteria. Avoid rewarding the same benefit under several labels. Record who approved weights before seeing the ranking and test plausible changes.

</details>

### 3.02 · Functional specification and operational readiness (M3-D02)

**Functional need**

Define a measurable service output and test environment. Include representative loads, errors and degraded conditions. A brand name can prematurely exclude a solution that would meet the need.

Exprime le besoin en performance vérifiable.

IAM Syllabi v2.0 pp. 8–10, topic 3.02

Translate a service need into measurable functional and non-functional requirements before selecting equipment. Define normal and abnormal duty, availability, capacity, interfaces, maintainability, environmental conditions, training and evidence. Avoid specifying a favored design unless justified by compatibility or other constraints. Use acceptance criteria that can be tested, and trace every critical requirement to a verification method. Evaluate acquisition options with a business case that includes installation, commissioning, operational disruption and transition costs. Prepare a handover package covering unique identity, configuration, approved technical information, maintenance plan, spares, warranties, user competence and unresolved exceptions. Obtain authorization before relying on the asset.

**Example** · A new test bench must process a defined workload and produce traceable results. A useful acceptance test checks representative assets, records and failure handling, not simply whether the machine powers on.

**Exam trap** · A technical datasheet is a claim; verification evidence demonstrates that agreed requirements are met.

**Specify a backup service for 60 requests per hour and design its acceptance test.**

<details><summary>Compare your answer</summary>

A functional requirement describes output under stated conditions. Specify the arrival pattern, acceptable delays, duration, concurrent failures, measurement clock and evidence. A flat 60 per hour test may hide failure during a burst of 30 in five minutes. Include degraded operation and recovery with agreed acceptance thresholds.

</details>

### 3.03 · Procurement evaluation and design for maintainability (M3-D03)

**Procurement route**

Compare supplier capacity, competition, interface risk and retained expertise. Bundling can reduce coordination effort while increasing lock-in. Test who holds acceptance information if the main contractor exits.

Le découpage du marché déplace les risques.

IAM Syllabi v2.0 pp. 8–10, topic 3.03

Choose a procurement approach proportionate to value, complexity and risk: competitive tender, framework call-off, negotiated specialist procurement or other authorized route. Establish evaluation criteria and weights before reviewing bids; use pass/fail for mandatory requirements. Assess whole-life cost, reliability evidence, maintenance access, spare availability, technical documentation, competence transfer and contractual support. Review practical installation constraints such as physical access, utilities, interfaces and outage windows. Define milestones, acceptance, change control and warranty response in the contract. Document conflicts of interest, scoring and approval. Review supplier performance after award and preserve the design rationale for future modifications.

**Example** · A cheaper pump needs a proprietary tool and seven-day specialist call-out; the alternative uses standard parts. Compare service impact and lifecycle costs under realistic failure and support scenarios before selecting.

**Exam trap** · Weighted scoring cannot compensate for failure to meet a mandatory legal or technical requirement.

**Bid A costs 90 and needs 8 labour hours per intervention. B costs 110 and needs 3. Labour costs 2 per hour. Find break-even. Assume equivalent service and zero discounting.**

<details><summary>Compare your answer</summary>

B saves (8 − 3) × 2 = 10 per intervention. Its premium is 20. Two interventions give equality and the third favours B before discounting. Verify access time with a representative maintainer and include parts, downtime and training. A labour saving creates cash only when spending changes.

</details>

### 3.04 · Selecting maintenance and inventory strategies (M3-D04)

#### A repairable spare is also a future return

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 3.04, p. 9 · illustrative repair loop*

A fleet uses identical exchange units. A defective unit is removed, an approved spare is fitted, and the removed unit goes to a workshop. Returning the repaired unit to serviceable stock requires acceptance. A shelf count combining ready, reserved and awaiting-test units can overstate cover. Follow each serial number through issue, return, repair, verification and restocking.

Three serviceable spares are available on Monday morning. One replacement is needed on Monday and two on Tuesday. One repaired unit comes back on Wednesday but is accepted only on Thursday. Another replacement is required on Wednesday. After Monday, three minus one leaves two. Tuesday consumes both. There is a shortfall of one on Wednesday even though a unit has physically arrived.

Consider a qualified loan pool, earlier acceptance capacity, a different repair arrangement or extra stock. Compare the consequences of a late restoration with holding cost, obsolescence, compatibility and the risk that a common defect removes several units at once. Rebuild the timeline under a late-return scenario. En français, vérifie quand la pièce redevient réellement disponible pour l’ordre de travail.

**A manager proposes moving the Thursday test to Wednesday afternoon. The replacement is needed at the start of Wednesday. Does this resolve the gap?**

<details><summary>Check your reasoning</summary>

No. The deadline precedes acceptance. Verify whether an already approved spare can arrive before that deadline, or whether the service owner can authorise an alternative arrangement. A daily balance can hide a failure within the day.

</details>

**Stock positioning**

Compare restoration tolerance with replenishment lead time and its variation. Pooling lowers aggregate stock when demands diversify. Local stock reduces transfer delay. Verify compatibility, shelf life and simultaneous demands.

Un stock disponible trop loin peut être inutilisable.

IAM Syllabi v2.0 pp. 8–10, topic 3.04

Begin with required functions, functional failures, failure modes, effects and consequences. Select a condition-based task only where degradation is detectable with enough time for action; select scheduled replacement or restoration where age-related failure and an effective interval justify it. Hidden failures may require an appropriate failure-finding task. Run-to-failure can be rational for low-consequence items with practical restoration arrangements, but not where mandatory controls or intolerable risk prohibit it. Review task effectiveness from data. Classify spare parts by failure impact, lead time, demand variability, repairability and obsolescence. For steady demand, a simple reorder point is lead-time demand plus safety stock; use a different model where demand is intermittent or uncertain.

**Example** · A part averages four issues per week, supplier lead time is three weeks and approved safety stock is five. The simplified reorder point is 4×3+5=17 units; inventory position includes outstanding orders and backorders as defined by policy.

**Exam trap** · Criticality is not purchase value. A cheap seal with long lead time may have severe service consequences.

#### Choosing a response to each failure mode

State what the user needs, how the function can fall short and what mechanism causes the shortfall. A pump can lose output through gradual wear or fail to start because a hidden permissive signal is absent. The functional consequence may be similar while the useful interventions differ.

For detectable deterioration, compare the earliest reliable warning to the longest credible detection and response delay. For age-related deterioration, ask whether restoration actually resets the failure mechanism. A hidden protective function may need a specific functional check. For a low-consequence failure, run-to-failure needs a recovery and spare strategy. If consequences remain unacceptable, escalate for redesign or other risk treatment.

Stock policy is part of the decision. Let d be mean weekly demand, L lead time in weeks and SS the protective stock. In a simple continuous-review policy the reorder point is dL + SS. Compare it to inventory position, usually on-hand plus on-order minus backorders. This model does not set the order quantity. Intermittent demand, shelf life and shared outages can invalidate a simple buffer.

**With d = 3, L = 4, SS = 5, on-hand 12, on-order 9 and backorders 3, has the reorder trigger been reached?**

<details><summary>Compare your answer</summary>

Demand during lead time is 12. Add 5 to get 17. Inventory position is 12 + 9 − 3 = 18. Under a trigger at or below 17 it has not yet fired. If the incoming order cannot arrive when assumed, recalculate rather than treating an overdue delivery as protection.

</details>

IAM syllabus 3.04, 3.06, 8.02 · ISO/TC 251 §8.1

**A component fails without age dependence. A measurable precursor appears 3–7 weeks before failure. How would you evaluate monitoring?**

<details><summary>Compare your answer</summary>

A fixed replacement age has weak support for this mechanism. Estimate detection reliability and the time needed to confirm, plan and respond. A fortnightly check plus two weeks to act can exceed the shortest three-week warning. Consider faster detection, shorter logistics or redesign, and verify residual risk against the decision criteria.

</details>

### 3.05 · Rationalization, renewal and post-investment appraisal (M3-D05)

**Rationalisation**

Align time stamps before summing demand. Model simultaneous peaks, transfer time and loss of the remaining facility. A mean utilisation below full load does not establish a safe opportunity to consolidate.

Les pointes peuvent être simultanées.

IAM Syllabi v2.0 pp. 8–10, topic 3.05

Evaluate asset capacity, utilization, service need, condition, obsolescence, redundancy and system dependencies. Rationalization may consolidate, standardize, relocate or retire assets, but reduced asset count is not inherently better. Compare a future-state configuration with the baseline and simulate normal operation, peak demand and credible outages. Include transition costs, spare conversion, training and contractual impacts. Plan decommissioning with authorized isolation, environmental handling, record retention and financial reconciliation. Define expected benefits before approval, then perform a post-investment appraisal comparing actual costs, service, risks and outcomes with the baseline. Record unintended consequences and adjust remaining plans.

**Example** · A service can consolidate two lightly used testing benches into one. Average demand fits one bench, but the second supplies contingency when calibration or repair takes the primary out of service. Evaluate outage exposure and verified alternative capacity before disposal.

**Exam trap** · Low utilization of a reserve asset can be intentional and valuable.

**A replacement was expected to save 50,000 annually. Reported spend fell by 60,000 while activity fell by 25%. Did it succeed?**

<details><summary>Compare your answer</summary>

Build a counterfactual. If old spend was 200,000 and entirely variable, comparable spend at lower volume would be 150,000. Actual spend is 140,000. The implied incremental saving is 10,000. Split fixed costs, adjust prices and service mix, and confirm whether service quality changed before assigning causality.

</details>

### 3.06 · Work management and scheduling controls (M3-D06)

**Work execution**

Planning defines method, resources and prerequisites. Scheduling commits a feasible time and team. Test readiness before commitment and retain a separate record of emergency changes after the freeze.

Préparer le travail précède sa programmation.

IAM Syllabi v2.0 pp. 8–10, topic 3.06

Distinguish planning from scheduling. Planning defines the job scope, sequence, competence, parts, tools, safety controls, duration and acceptance evidence. Scheduling assigns executable work to time and resources after checking readiness and production constraints. Separate requested, approved, planned, scheduled, in-progress, technically complete and closed states according to the organization's workflow. Prioritize emergent work by consequence and risk, protect critical planned work and communicate changed commitments. Capture actual labour, parts, downtime, failure mode and test results. Review backlog by risk and age, not count alone. Use feedback to revise job plans and resource assumptions. Track reasons for schedule breaks without incentivizing false closure.

**Example** · An overdue job lacks a required specialist and spare. Scheduling it repeatedly creates false compliance expectations. Flag its readiness constraint, assign an owner, arrange supply and competence, and escalate the residual service risk.

**Exam trap** · Closing a work order is an administrative action; technical completion and successful verification may be separate gates.

**A planner reports 95% schedule compliance after deleting unfinished work every Friday. Rebuild the measure.**

<details><summary>Compare your answer</summary>

Freeze the agreed weekly baseline and keep a change log. With 40 original jobs, 32 completed as planned and six urgent additions completed, baseline attainment is 32/40 = 80%. Report emergency load and deferral risk separately. A job count can hide the displacement of large jobs, so reconcile hours too.

</details>

### 3.07 · Whole-life cost model construction and validation (M3-D07)

**Cost assurance**

Separate task quantity, labour time, rate, material and access. Compare predicted and actual work of equivalent scope. Keep unusual jobs visible and update the estimate with a version and reason.

Une moyenne globale masque les conditions d’accès.

IAM Syllabi v2.0 pp. 8–10, topic 3.07

Define the purpose, service boundary, horizon, base date and discount convention before collecting costs. Structure costs into acquisition, installation, operation, energy, planned maintenance, failures, spares, renewals, disposal and residual proceeds. Identify shared overheads and avoid charging both a fully burdened labour rate and the same overhead separately. Use quantities times verified unit costs, with source, date and confidence. Discount cash flows consistently. Test major assumptions independently and in coherent scenarios; show the break-even point where choices reverse. Compare actual costs with modeled values during operations and update the model rather than retaining obsolete assumptions. Keep non-monetary service and risk effects visible.

**Example** · A unit costs 10k now, 2k at each of years 1 and 2, and has 1k residual at year 2. At 5%, present cost = 10,000+2,000/1.05+(2,000−1,000)/1.05² ≈ 12,812. Use end-year timing as assumed.

**Exam trap** · Salvage is a net receipt; disposal is a cost. Their signs matter.

**Compare a proposal costing 100 now, 12 at each year-end for two years, and 5 disposal less 9 salvage in year two. Use 10%.**

<details><summary>Compare your answer</summary>

Draw the time axis. Year one costs 12. Year two costs 12 + 5 − 9 = 8. Present cost is 100 + 12/1.1 + 8/1.21 = 117.52. Reconcile the undiscounted 120 first. Keep receipts negative in a cost model and check when the terminal costs actually occur.

</details>

### Acquisition decision and lifecycle cost

**Compare two equivalent five-year service options (undiscounted). A costs CHF 40,000, annual operating and maintenance cost CHF 9,000, disposal CHF 2,000, salvage CHF 5,000. B costs CHF 55,000, annual costs CHF 5,000, disposal CHF 1,000, salvage CHF 4,000. Identify the financial preference, then three nonfinancial checks and commissioning evidence.**

<details><summary>Compare your answer</summary>

A = 40,000 + 5 × 9,000 + 2,000 − 5,000 = 82,000. B = 55,000 + 5 × 5,000 + 1,000 − 4,000 = 77,000. B is CHF 5,000 cheaper on these assumptions; discount timing before a real investment decision. Verify safety and compliance, service availability, technical compatibility, supplier support and transition risk. Acceptance evidence includes functional tests, commissioning records, maintenance instructions, training and approved handover.

</details>

## M4 · Assessing and Managing Asset Management Risks

### 4.01 · Risk process and assessment (M4-L01)

#### Keep a risk control accountable after the project closes

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 4.01, p. 11 · fictional standby service*

A control room depends on backup power. A successful start signal has been used as evidence that the whole service can continue. Ask what could happen between starting and delivering the required duty. A changeover fault could interrupt dispatch while the engine is running. Describe that event, exposed functions, affected groups, duration and consequences before assigning a rating. Escalate a dependency affecting several sites through the organisation’s risk process with a shared scenario identifier.

The asset lead specifies the performance needed under representative demand. Competent operators supply authorised test results including load, duration, unsuccessful transfers and recovery. The control owner reviews exceptions and validates changes to the test method. The service owner evaluates remaining exposure against approved criteria and identifies alternate cover while the issue is unresolved. Changing neighbourhood restrictions, fuel cost and access arrangements can invalidate earlier assumptions. Keep the basis of each decision and its review trigger.

A change programme can finish every planned task while the control still fails. Track implementation milestones and separately track failures per comparable demand, duration of lost service and repeat causes. Review the procedure with users after an exception, verify the corrective action and update both the operational and enterprise risk records. Un contrôle réalisé et un risque maîtrisé sont deux jugements différents.

**There were two failures in ten comparable trials, followed by one in twenty. Can the owner close the issue?**

<details><summary>Check your reasoning</summary>

The observed rates fell from 2 ÷ 10 = 20% to 1 ÷ 20 = 5%. That is 15 percentage points. The small samples leave uncertainty and one failure remains. Investigate it, confirm comparability, check any binding performance criteria and obtain an authorised decision on residual risk before closure.

</details>

#### Choose a risk method and test whether the barriers really work

Start with an objective at risk. State the initiating event, loss of control and consequences separately. A risk matrix supports screening when data are limited. Its categories are ordinal. A score of eight need not represent twice the expected harm of four. Reconsider rare severe outcomes and binding requirements outside a simple ranking.

FMEA works forward from failure modes to local and service effects. Fault tree analysis works backwards from an unwanted top event through AND and OR gates. Event trees follow alternative outcomes after an initiating event. A bow-tie joins threats and consequences around loss of control, showing preventive barriers on the left and mitigating barriers on the right. Name the performance standard, failure mechanism, owner and test for each barrier.

Suppose the initiating probability is 0.02 per period. A preventive barrier fails on 10% of demands. Given both events, a recovery barrier fails with probability 0.20. The specified severe path has probability 0.02 × 0.10 × 0.20 = 0.0004. Conditional probabilities matter. Two controls using the same unreliable sensor cannot simply be credited as independent. Test alternative paths, consequence ranges, assumptions and whether the residual exposure lies within authority.

*IAM Syllabi v2.0 · 4.01 · p. 11*

**Both a warning and an automatic interlock read the same transmitter. Where should the audit start?**

<details><summary>Check your reasoning</summary>

Trace failure of the transmitter through both barriers, verify proof-test scope and look for a genuinely independent means of detection. Amend the scenario before crediting redundancy. An inspection record alone cannot prove current effectiveness.

</details>

Establish scope, context, risk criteria and communication arrangements. Identify causes, events and consequences; analyze likelihood, impact and uncertainty; evaluate against criteria; choose treatment; monitor and report. Record owners, deadlines and residual risk. Integrate with enterprise risk management rather than operating an isolated register. ISO 31000 provides risk management guidance, not a certifiable management system.

**Example** · A fleet manager identifies supplier delays, technical failures and missing inspection evidence, evaluates impacts and assigns control owners.

**Exam trap** · Ordinal matrix scores are prioritization aids, not exact numerical probabilities or monetary values.

### 4.01 · Criticality, FMEA and bow-tie (M4-L02)

Criticality reflects the consequences of losing a required asset function in its system context; combine with likelihood and control effectiveness when evaluating risk. Failure modes and effects analysis (FMEA) identifies how functions fail, effects and controls. A bow-tie links threats to a central event and consequences, with preventive and mitigative barriers. RPN products can obscure severe outcomes, so use professional judgment and mandatory constraints.

**Example** · A test bench's loss affects an entire fleet; analyze common-cause dependencies and backup capability.

**Exam trap** · Criticality and condition are not interchangeable. A new asset may be highly critical.

### 4.01 · Treatment and risk economics (M4-L03)

Treatment may avoid, reduce, share or retain risk with authorized acceptance. Preventive measures reduce likelihood; recovery and containment reduce consequences. Compare incremental cost and benefit where meaningful, but respect legal and safety constraints. Expected annual loss can be approximated as probability times consequence for a defined scenario; it does not capture every tail risk or societal impact.

**Example** · A backup service reduces expected outage cost, but its activation time and supplier capacity must be tested.

**Exam trap** · Insurance transfers some financial consequences; it does not eliminate service or safety risk.

### 4.02 · Continuity and contingency planning (M4-L04)

#### Test recovery as the customer experiences it

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 4.02, p. 11 · fictional disruption*

A warehouse loses access to its inventory system. Trace which services stop first. Urgent dispatch may depend on confirming issue status, while routine replenishment can wait. Identify what the minimum service must deliver, which records can support it, what event activates fallback, who gives authority and who informs affected users. Compare a local read-only snapshot with transfer to a second store. Check whether both depend on the same connection.

Exercise the chosen route with actual role coverage, realistic transport times, approved alternative records and someone able to reconcile issues once service resumes. Record detection, decision, mobilisation, transfer and verification times separately. An exercise that stops when a contractor arrives cannot establish when a customer receives the service. Test the loss of a key person and the availability of the alternate team during peak demand.

Un objectif de reprise se mesure jusqu’au service minimum convenu. Close the exercise by comparing the result with the target, naming owners for shortfalls and retesting after corrections. Validate data reconciliation before retiring fallback.

**The recovery target is 90 minutes from disruption. Detection takes 10 minutes, authorisation 15, mobilisation 35, transport 25 and confirmation 10, all in sequence. What if mobilisation and transport can overlap by ten minutes?**

<details><summary>Check your reasoning</summary>

The first timeline totals 10 + 15 + 35 + 25 + 10 = 95 minutes. The target is missed by five. Verified overlap would give 95 − 10 = 85 minutes and five minutes of margin. Demonstrate that people and resources really permit the overlap, including on nights.

</details>

#### Measure resilience through the service deficit

*IAM Anatomy v4, §7.5.6, pp. 66–67*

Business continuity planning defines how priority services continue through disruption. Resilience analysis also asks how far capability falls, how quickly it recovers and what can be learned. Start from the minimum acceptable service, threats and interdependencies. Evaluate both measures that reduce the initial drop and measures that shorten recovery.

Assume demand for ten equipment checks per hour. During two hours of disruption only four can be completed per hour. The next three hours permit eight per hour. Deferred checks = (10−4) × 2 + (10−8) × 3 = 18. Restoring throughput to ten per hour stops further growth but leaves eighteen waiting. At thirteen per hour the spare rate is three. Clearing the backlog requires 18/3 = 6 further hours under constant demand.

Plot demand and output over time. The accumulated shortfall represents a queue only if unfinished work really waits. A missed one-time deployment cannot be recovered by doing more tomorrow. Test shared facilities, communications and staff availability in a rehearsal. Update the recovery assumptions using observed times.

**Two options have the same total shortfall. Are they equivalent?**

<details><summary>Check your reasoning</summary>

A deeper initial loss may breach an essential service floor. Compare minimum service, time below that floor, critical users affected, unmet demand and full clearance time before ranking.

</details>

#### Design an exercise that can disprove a recovery plan

Business impact analysis starts from disruption to services and how its effects grow over time. Identify the minimum acceptable service and tolerable interruption. A recovery time objective concerns how quickly a function must return. A recovery point objective concerns how far data may roll back.

For an EAM outage, test access to current restrictions, manual issue logs, authority to approve work and reconciliation after restoration. Include a realistic complication such as loss of the usual supervisor. Measure from disruption to usable service and record unprocessed transactions separately.

*IAM Syllabi v2.0 · 4.02 · p. 11 · Anatomy §§7.5.5–6*

**The database is online in one hour but staff need four more hours to reconcile releases. What time matters?**

<details><summary>Check your reasoning</summary>

Report technical restoration at one hour and operational recovery at five hours if release cannot resume until reconciliation. Compare the latter with the service objective.

</details>

Business impact analysis identifies critical services, dependencies, disruption impacts and tolerable outage. Set recovery objectives and develop response, alternate capacity, communications, escalation, resources and recovery procedures. Test and revise plans through exercises and incidents. RTO targets restoration time; RPO concerns acceptable data loss measured in time.

**Example** · If an EAM system is unavailable, use controlled offline records, critical service checks and a reconciliation process when restored.

**Exam trap** · A backup that has never been tested is an assumption, not proven recovery capability.

### 4.03 · Audit, review and improvement (M4-L05)

#### Give the oversight committee a usable account

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 4.03, p. 11 · worked review*

A new EAM release automatically closes some orders. Completion rises while users report more missed handovers. Start with the stewardship question. Are assets fit for the promised service and are managers disclosing exceptions? Choose verified handovers per required handover, preserve the original due dates, and define the evidence, cut-off, exclusions and accountable reviewer. Pair this service measure with late verification counts and causes.

Trace a sample in both directions. From completed orders find the associated release evidence. From dispatch records check whether every required release was represented in EAM. Compare old and new closure logic on the same records. Control the change through approval, test results, release criteria, a fallback and a post-release review. An auditor compares evidence with a defined criterion. Management chooses how to address the implications for resources and remaining risk.

A stewardship report gives the governing body the trend, confidence limits where justified, known omissions, material exceptions, owners, dates and decisions requested. Link each action to the measure that would show effectiveness. Rendre compte implique de signaler aussi les limites de ses propres chiffres.

**An audit finds 6 unsupported releases in 30 records deliberately selected from exceptions. Can the report state that 20% of all releases lack support?**

<details><summary>Check your reasoning</summary>

Six divided by thirty gives 20% in the selected records. Selection targeted anomalies, so the population rate is unknown. Report the finding and its selection method, investigate affected records, and define a representative check or complete reconciliation to estimate the wider extent.

</details>

#### Ask three assurance questions about the same event

*IAM Anatomy v4, §7.3.4, pp. 55–56*

Asset assurance concerns the item or system and its required function. Assurance about asset management concerns how people make and deliver decisions. Assurance about the management system concerns whether responsibilities, controls, review and improvement arrangements work across the defined scope. A single record has limited power across these levels.

For a missed inspection, first establish the equipment identity, current condition and restrictions. Then trace the technical basis of the work, actual scheduling and escalation. Finally examine how changes to maintenance rules are approved, communicated and checked across the population. Compare sites that share the same rule, including assets with no generated order.

A defensible finding states the applicable criterion, evidence, deviation and consequence. Record sampling limits and uncertainty. Use evidence from records, observation and interviews to test competing explanations. Retain the follow-up that shows whether the intervention worked.

**A valid test certificate exists today. Does it close the wider finding?**

<details><summary>Check your reasoning</summary>

It may establish current status for the tested item within scope. The previous lapse, other affected assets and the control that allowed the lapse still require assessment and effectiveness evidence.

</details>

#### Design independent assurance

Monitoring shows what happened. Assurance asks how much confidence decision makers can place in processes, controls and evidence. A management review evaluates suitability and effectiveness and can authorise changes. An audit needs defined criteria, a scope, competent reviewers and sufficient independence for its purpose.

Trace one requirement through planning, work records and actual condition. Reverse the direction on a physically selected asset to detect omissions. Triangulate records, observation and interviews. Report the requirement, evidence, gap and consequence separately. Assign a corrective action and verify the outcome after implementation.

*IAM Syllabi v2.0 · 4.03 · p. 11 · Anatomy §7.3.4*

**The team that designed the migration signs off its own test. What additional assurance would help?**

<details><summary>Check your reasoning</summary>

Have a competent independent reviewer select critical records, repeat reconciliation and challenge exceptions. Match independence and effort to decision consequence.

</details>

Internal audit obtains and evaluates evidence against defined criteria with appropriate impartiality. Management review evaluates suitability, adequacy and effectiveness, resources, changing context, risk and improvement opportunities. Track findings, root causes, corrective actions, ownership and effectiveness. Distinguish leading indicators of control from lagging indicators of outcomes.

**Example** · Sample inspection records against applicable criteria, investigate repeated gaps and verify corrective action with fresh evidence.

**Exam trap** · Correcting one record is correction; removing its systemic cause is corrective action.

### 4.01 · Risk assessment methods and control effectiveness (M4-D01)

**Barrier assessment**

Define success under the conditions of demand, including shared dependencies. A start signal confirms activation only. Compare performance evidence to the intended control and revise the risk estimate where justified.

Déclenchement et efficacité sont distincts.

IAM Syllabi v2.0 pp. 11, topic 4.01

Specify risk criteria, time frame, impact dimensions, data quality and authority before scoring. A qualitative matrix helps rank scenarios but ordinal scales do not behave like measured monetary values. FMEA begins with functions and modes; fault-tree analysis starts with an undesired event and explores contributing combinations; bow-tie analysis connects threats, barriers and consequences. Assess control effectiveness through evidence of design, implementation and ongoing performance. Consider common-cause failures and dependencies. For a simplified scenario, expected loss is probability times consequence; compare before and after treatment, plus treatment cost, while keeping severe nonfinancial consequences and mandatory obligations separate. Assign risk owners, escalate beyond authority and review after change.

**Example** · A 20% annual outage probability and 50k financial consequence imply 10k expected annual loss. A 3k/year control reduces probability to 8%, implying 4k remaining expected loss and 3k net expected benefit. Validate assumptions and safety requirements separately.

**Exam trap** · Multiplying ordinal severity and likelihood ranks does not produce a probability or a currency amount.

**Two barriers each fail on 10% of demands. Is joint failure 1%?**

<details><summary>Compare your answer</summary>

The product rule here needs independence, or a conditional probability equal to the marginal one. If both depend on one power source, estimate the common cause separately. If the second fails on 40% of demands where the first failed, joint failure is 0.10 × 0.40 = 4%. Verify dependence with test and incident evidence.

</details>

### 4.02 · Continuity planning and exercising recovery (M4-D02)

**Contingency readiness**

Start the clock at disruption. Include detection, authorisation, mobilisation, transfer and verification. Capture bottlenecks and retest actions. Separate restoration of a component from restoration of service.

Chronomètre le retour du service complet.

IAM Syllabi v2.0 pp. 11, topic 4.02

Use a business impact analysis to identify critical services, dependencies, acceptable disruption and recovery requirements. Define response roles, communications, alternate service capacity, required resources, escalation, recovery sequence and criteria for safe return to normal. Distinguish maximum tolerable disruption from an RTO target; RPO concerns permissible data loss in time units. Evaluate dependencies such as common power, location, network or supplier: two assets sharing a single point of failure may not provide independent redundancy. Exercise plans at suitable levels, record observations, assign corrective actions and test closure. Update arrangements after changed conditions and verify that contact lists, contracts and resources remain available.

**Example** · A service can tolerate eight hours without a testing system and targets restoration in four hours. Backup processing is at another site but both sites use the same authentication service. Test shared dependency failure, access, capacity and reconciled records during an exercise.

**Exam trap** · A recovery plan that exists on paper is not evidence of tested capability.

**Service must resume in four hours. Travel takes one hour, setup two and verification two. Is a two-hour equipment restoration promise enough?**

<details><summary>Compare your answer</summary>

Map the critical path from disruption to verified service. Sequential tasks take five hours even before activation delays. Identify what can genuinely overlap and whether the same people are needed. Exercise the fallback under loss of the primary site. Record actual service recovery separately from acceptable data loss.

</details>

### 4.03 · Assurance, stewardship and management review (M4-D03)

**Stewardship**

Combine trends, uncertainty, control effectiveness and decisions required. Name the accountable owner and due date for each material exception. An audit sample informs this report but does not replace management accountability.

Rendre compte inclut les décisions attendues.

IAM Syllabi v2.0 pp. 11, topic 4.03

Define audit criteria, scope, sampling method, evidence and impartiality. A finding should identify the requirement, observed evidence and gap; distinguish correction of the immediate issue from corrective action addressing its cause. Management review considers results, changing context, risk, performance, resources and improvement decisions; it is not the same as auditing individual records. Stewardship reporting demonstrates how entrusted assets, funds, risks and outcomes are being managed. Combine leading control indicators with lagging service outcomes and explain uncertainty or exceptions. Track actions with owners, due dates, verification criteria and escalation; test effectiveness after a suitable period.

**Example** · An audit finds 12 overdue critical tests. Correcting the individual records or completing tests is immediate action. Investigate why work generation, scheduling or escalation failed, change the relevant control, and verify recurrence over several cycles.

**Exam trap** · An action marked closed is not necessarily effective; verify the intended outcome.

#### Auditing control effectiveness and future exposure

Choose the assertion first. A report that says all critical work is complete can be tested for completeness by starting with the population of assets due and tracing forward. Starting exclusively with closed jobs cannot reveal missing work orders. For occurrence, select reported closures and trace back to source evidence and the asset.

Record the criterion, observation, evidence, population affected and consequence of any gap. A correction repairs the observed record. A corrective action addresses the mechanism generating the defect. To check effectiveness, sample later transactions that had an opportunity to fail. Management review decides whether capability or resources must change.

The 2024 predictive action concept is broader than a predictive-maintenance algorithm. Examine trends in workload, workforce, supply and deterioration that could impair future objectives. Define a trigger, lead time and owner. A dashboard without a decision path has limited value.

**An audit tests 40 closed jobs with perfect paperwork. Can it conclude that all 120 eligible assets received service?**

<details><summary>Compare your answer</summary>

No. Establish the eligible asset population independently and reconcile due dates, valid exemptions and completion evidence. The sample addressed documentation of recorded closures and could miss assets for which no job was generated.

</details>

IAM syllabus 4.01–4.03 · ISO/TC 251 §10.3

**A corrective action is closed when a new form is issued. How would you audit it?**

<details><summary>Compare your answer</summary>

Trace the original nonconformity to its cause. Test version control at points of use, observe completion and sample records across shifts. Compare recurrence over similar exposure after enough opportunities for failure. Management review should decide whether the action, resources and wider controls remain adequate.

</details>

### Criticality and continuity

**One critical testing facility has a 10% annual probability of an outage costing CHF 80,000. A backup arrangement costs CHF 3,000/year and is estimated to reduce consequence to CHF 20,000 at the same probability. Assess expected loss before and after, net expected benefit, and limitations; sketch a contingency plan.**

<details><summary>Compare your answer</summary>

Before: 0.10 × 80,000 = 8,000/year. After: 0.10 × 20,000 = 2,000/year. Expected avoided loss = 6,000; net after backup cost = 3,000/year. This simplified expected value excludes uncertainty, severe nonfinancial consequences, shared failures and mandatory constraints. Define recovery objectives, tested backup activation, responsible owner, contact/escalation, records and periodic exercise. Confirm residual risk and document approval.

</details>

## M5 · Financial and Business Impact

### 5.01 · Service needs and strategic financial requirements (M5-L01)

#### Estimate when a critical service will run short

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 5.01, p. 12 · fictional network*

Start by asking who depends on each service, which peak must be met and how long substitutes can maintain it. Verify requests, refusals and forecast changes with users. A recently installed interface can be critical if its loss disconnects every depot. An older unit can have little service impact where a compatible substitute exists. Record the consequence of loss separately from condition and probability of failure.

Build a year-by-year picture of capacity. A fleet has 30 suitable units today. In two years, four may lose technical support and two others may be under overhaul. Assume unsupported units cannot count towards the approved service offer. Available capacity then becomes 30 − 4 − 2 = 24. If demand reaches 26 and two additional standby units are required, the shortfall is 26 + 2 − 24 = 4. Confirm that withdrawal and overhaul lists do not overlap.

Compare retaining support, moving work windows, borrowing capacity and purchasing. Consider changing accessibility requirements, public expectations, waste effects, energy prices and financing constraints. Name the assumptions that will trigger a changed funding date and what happens if action is delayed. Une dégradation probable doit influencer le calendrier de financement avant la panne.

**How does the case change if support is extended for three units but demand grows to 28?**

<details><summary>Check your reasoning</summary>

Available capacity becomes 24 + 3 = 27. Requirement becomes 28 + 2 = 30. Three units remain uncovered. Verify whether support extends to parts and competence, and check the timing of peak demand before committing funds.

</details>

#### Reconcile TOTEX, valuation and service value

*GFMAM Landscape v3.0 (2024), §1.3, pp. 18–19*

Costing captures resources consumed over a defined lifecycle. Total expenditure, often called TOTEX, brings capital and operating expenditure into the same decision. State whether totals are undiscounted or in present terms. Valuation assigns financial amounts to assets on a defined basis under applicable rules. Service value can include avoided disruption and public outcomes that do not appear in the asset balance.

For an illustrative five-year contract, purchase costs 60k, commissioning 5k, annual operating payments 8k and disposal 3k. Gross undiscounted expenditure is 60 + 5 + 5 × 8 + 3 = 108k. A separate resale receipt of 6k gives a net outflow of 102k. Neither number establishes a current market value. An annual depreciation charge must not be added again to this cash model.

Reconcile purchase orders to commissioned units and replacement events. Define consistent allocation rules for shared labour, stores and overhead. Distinguish original estimates, actual costs and future forecasts. A cost per operating hour may unfairly penalise reserve capacity, so pair it with the service obligation it protects.

**A buyer quotes a replacement cost of 75k. Should finance record that as the carrying amount?**

<details><summary>Check your reasoning</summary>

The quote is relevant to replacement planning. Finance must determine the applicable measurement basis and evidence. Keep the valuation question separate from the investment decision and document the intended use of each figure.

</details>

#### Reconcile financial records with the engineering view

Finance asks when cash is needed, how expenditure affects reported results and whether future commitments are sustainable. Engineering asks what function remains, how the asset degrades and when intervention is needed. A financial register can group a system into one item while the technical register tracks its replaceable units. Keep a controlled cross-reference, effective dates and responsibility for reconciliation.

Separate acquisition cash, operating cash and accounting allocation. For a teaching example, assume straight-line depreciation on CHF 110,000 with a CHF 10,000 residual over ten years. Annual expense = (110,000 − 10,000)/10 = 10,000. After four full years the carrying amount is 70,000 if nothing else changed. It tells you neither the resale price nor how long the system can safely operate.

Build a multi-year renewal profile from cohorts, condition, obsolescence, demand and lead times. Compare committed funds and borrowing constraints against the time profile. A postponed renewal can reduce this year’s outflow while increasing later outage costs and simultaneous replacements. Show the funding gap and consequences to decision makers. Actual accounting treatment depends on the applicable rules and finance policy.

*IAM Syllabi v2.0 · 5.01 · p. 12*

**What should be done when a fully depreciated asset remains in use?**

<details><summary>Check your reasoning</summary>

Keep its operational identity and maintenance obligations current, confirm the financial treatment with finance, assess service risk and update the renewal forecast. Zero book value alone gives no retirement date.

</details>

Understand current and future demand, asset condition, criticality, service obligations, social and environmental constraints. Financial plans must reflect the service and risk implications of investment and underinvestment. Align engineering and finance definitions; a physical asset register and financial fixed-asset register serve different but reconcilable purposes.

**Example** · A fully depreciated fleet may remain operationally essential and still require maintenance and replacement funding.

**Exam trap** · Book value is not the same as replacement cost, condition or criticality.

### 5.02 · Capital, operating cost and financial appraisal (M5-L02)

#### Separate fast repayment from value over the full horizon

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 5.02, p. 12 · incremental appraisal*

Management wants to reduce paid rework. Compare doing the minimum, changing the process and acquiring equipment. Verify that every candidate meets the service constraints. Work with finance to distinguish an actual reduction in invoices from spare time that could be used for other tasks. Express each option as changes from the same reference case.

Two feasible projects each cost CHF 10,000 now and save CHF 5,000 at the end of each of the first two years. Simple payback is two years for each. A then stops paying. B saves a further CHF 3,000 at the end of year three. At 10%, the first two savings are worth 5,000 ÷ 1.10 = 4,545.45 and 5,000 ÷ 1.10² = 4,132.23 today. Using unrounded terms, A has NPV of −1,322.31. B adds 3,000 ÷ 1.10³ = 2,253.94, giving NPV of CHF 931.63.

Ask what must be true for B to deliver that third payment. An expiring supplier agreement could eliminate the saving. Identify the owner of the renewal decision and ask whether residual risks and benefits beyond cash would change the ranking. Le délai de récupération simple ignore les flux plus tardifs.

**If B needs an additional CHF 1,500 service payment at the end of year three, should it be selected solely for its positive financial return?**

<details><summary>Check your reasoning</summary>

Deduct 1,500 ÷ 1.10³ = 1,126.97 today. B falls to roughly −195.34. It still ranks ahead of A but falls below a feasible zero-increment reference case. Review whether binding requirements, other benefits or a different option change the decision.

</details>

#### Compare investment metrics when they disagree

Discounted cash flow recognises that timing affects value. Payback measures how long cumulative flows take to recover the initial investment. Simple payback ignores subsequent cash and discounting. NPV includes incremental flows over the chosen horizon at the required rate.

At 10%, A costs 100 and returns 110 in year one only. B costs 100 and returns 133.10 in year two only. A has NPV 110/1.1 − 100 = 0. B has NPV 133.10/1.21 − 100 = 10. A recovers cash earlier. B adds more discounted value if finance and service permit the wait.

*IAM Syllabi v2.0 · 5.02 · p. 12 · Anatomy §7.6*

**Should a positive NPV alone authorise B?**

<details><summary>Check your reasoning</summary>

No. Verify affordability, uncertainty, service, alternatives and authority. If cash is required before year two, investigate a feasible financing arrangement or revisit the choice.

</details>

CAPEX generally concerns acquisition or improvement of assets that meet accounting capitalization criteria; OPEX generally concerns operating expenses. Classification depends on accounting policy and applicable standards, not just invoice size. Compare incremental future cash flows. NPV discounts net cash flows; IRR is the rate making NPV zero; payback measures time to recover initial investment but ignores later returns and, if simple, time value.

**Example** · A replacement costs 50,000 and saves 15,000 per year for four years. Simple payback is 3.33 years; NPV depends on discount rate.

**Exam trap** · Depreciation is an accounting allocation, not ordinarily an additional cash outflow in an undiscounted purchase model.

### 5.02 · Decision economics and sensitivity (M5-L03)

Use incremental costs and benefits relative to a baseline. Exclude sunk costs from forward choice but include opportunity costs, relevant tax effects where appropriate, residual value and dependencies. Compare alternatives delivering equivalent service or explicitly value differing outcomes. Sensitivity varies key assumptions; scenario analysis varies coherent sets of assumptions.

**Example** · A training simulator already purchased cannot be justified for continued use solely because its acquisition was expensive.

**Exam trap** · Do not compare one option over five years with another over ten without adjusting the basis.

### 5.03 · Budgeting, resources and variance (M5-L04)

#### Reconcile delivery, spending and the work left over

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 5.03, p. 12 · annual planning*

Translate a service objective into work packages. For each, specify task volume, hours by qualification, parts, external services, access windows, owner, acceptance evidence and remaining risk. Check calendars with operations, obtain supplier commitments and include both recurring and exceptional work in the funding request. Assign authority to amend the plan and define when deferrals require escalation.

A workshop budgets 100 jobs with CHF 80 variable cost each and CHF 2,000 fixed cost. The plan totals 100 × 80 + 2,000 = CHF 10,000. It delivers 75 jobs for CHF 8,600. Against the original budget it appears CHF 1,400 under. A flexible budget at actual volume allows 75 × 80 + 2,000 = CHF 8,000. The lower volume accounts for CHF 2,000 less planned spending. Actual spending exceeds the adjusted benchmark by CHF 600.

Check comparable scope, material prices, extra effort and rework. Trace the 25 uncompleted jobs to service commitments, access constraints and their next feasible dates. Verify outcomes after completion. Un budget non dépensé peut révéler des travaux en retard.

**The remaining 25 jobs can be completed for CHF 90 variable cost each with no extra fixed costs. What is the forecast final cost?**

<details><summary>Check your reasoning</summary>

Add 25 × 90 = 2,250 to 8,600. The forecast of CHF 10,850 exceeds plan by CHF 850. Confirm the work can be completed with the authorised skills and funding before relying on the forecast.

</details>

#### Explain a budget variance without blaming the wrong person

Choose and state the sign convention. For costs, actual minus budget is positive when spending exceeds plan. Separate variation in activity volume from variation in unit rate. A flexible budget asks what actual volume would have cost at the planned rate.

Budget 100 jobs at CHF 50 gives 5,000. Actual 120 at CHF 55 gives 6,600. Flexible budget = 120 × 50 = 6,000. Volume effect = 6,000 − 5,000 = 1,000. Rate effect = 6,600 − 6,000 = 600. Total = 1,600. Investigate job mix, scope and urgency before attributing inefficiency.

*IAM Syllabi v2.0 · 5.03 · p. 12*

**What if the extra jobs were necessary preventive interventions?**

<details><summary>Check your reasoning</summary>

Compare the work with risk and service outcomes, update the forecast and investigate why volume differed. A cost overrun alone does not establish poor value.

</details>

Convert asset plans into annual and multi-year budgets for labour, materials, contracted services, CAPEX and contingency. Ensure resources are realistic and align funding with priorities. Compare actual and planned spending, investigate price, quantity and timing variances, then forecast completion and benefits. Distinguish underspend from genuine efficiency; postponed essential work may create a liability.

**Example** · A 20% maintenance underspend coincides with increasing overdue critical tasks, so it may be deferral rather than savings.

**Exam trap** · A positive budget variance alone is not evidence of improved value.

### 5.04 · Business case and benefits realization (M5-L05)

#### Write the approval request before buying equipment

*Certificate + Diploma · IAM Qualifications Syllabi v2.0 · 5.04, p. 12 · business case*

A regional testing service is considering another bench. Verify the strategic requirement against incoming demand, repeat tests, existing capacity, turnarounds and rejected requests. Separate a temporary surge from a sustained gap. If the true constraint is specialist availability, an additional bench may add costs without any increase in accepted output.

Present comparable options with a common service boundary, including the consequences of maintaining the present arrangement. A second shift could start quickly but depends on scarce staff. An external provider may absorb peaks but depends on transport and acceptance evidence. A new bench introduces commissioning, training, support and eventual removal. Record costs, dates, risks, benefits, ownership and confidence in each assumption. Identify who gains and whether the same benefit has been counted twice.

Request a specific decision, the resources needed now, the next gate, conditions for proceeding and authority to stop. Agree a baseline for accepted tests delivered on time and identify who will verify actual outcomes. Un dossier d’investissement doit permettre aussi de refuser ou de différer le projet.

**A proposal counts both reduced contractor invoices and the full value of internal hours released by ending the same contract. What should the committee ask?**

<details><summary>Check your reasoning</summary>

Follow the old and proposed work through payroll and contracts. Establish which charges disappear, what internal labour must replace the supplier, and whether any freed hours can be redeployed. Quantify separate effects only once. Return the case for revision if benefits depend on unverified labour assumptions.

</details>

#### Write a business case that can later be audited

State the need and the consequence of continuing current arrangements. Describe credible alternatives, selection criteria, funding, delivery dependencies, timing, sensitivities and risks. Make the decision requested explicit and distinguish a request to investigate from authority to invest.

For a new equipment register, trace each expected benefit to a baseline, measure, target date, benefit owner and independent source. A project may finish when software is accepted, but benefits can depend on several operating cycles. Schedule a post-investment review with authority to correct the operating process.

*IAM Syllabi v2.0 · 5.04 · p. 12 · Anatomy §4.2*

**Why retain the initial assumptions after the business case changes?**

<details><summary>Check your reasoning</summary>

They allow a later review to distinguish a changed context from estimation error or failed delivery. Retain the approved baseline and the reasons for each revision.

</details>

A business case defines the problem, objectives, options including baseline, constraints, costs, benefits, risk, assumptions, delivery plan and accountability. Quantify where credible; explain non-monetary benefits and dependencies. Establish benefit owners, baselines, measurement dates and post-implementation review. Seek approval at appropriate decision gates.

**Example** · A new RFID workflow estimates time savings, fewer identification errors and better evidence, then measures actual outcomes after rollout.

**Exam trap** · A business case is not a sales brochure; projected benefits are not realized benefits.

### 5.01 · Strategic finance, asset registers and underinvestment (M5-D01)

**Strategic funding**

Model future demand and usable condition together. Distinguish deterioration from obsolescence. Overlay lead times, price changes and future service requirements to identify when capability first becomes inadequate.

Projette la demande et la capacité utile ensemble.

IAM Syllabi v2.0 pp. 12, topic 5.01

Connect service objectives and expected demand to the financial consequences of maintaining, renewing or deferring assets. Distinguish asset condition, remaining technical service, depreciation and accounting carrying value. Reconcile physical identifiers with fixed-asset records using agreed mapping; one accounting asset may correspond to several maintainable components. Estimate both direct expenditure and the consequences of underinvestment, including increased failure risk, capacity restrictions and accelerated renewals. Coordinate finance and technical assumptions for useful lives, replacement profiles and budget timing. ISO/TS 55010:2024 provides guidance on alignment of financial and non-financial functions. Use approved accounting policy rather than assuming all long-lived equipment is capitalized.

**Example** · A fully depreciated machine remains fit for service, while a recently purchased unit suffers repeated unsupported failures. Accounting carrying value alone cannot rank technical renewal need. Compare future service, risk and cost.

**Exam trap** · A maintenance underspend can create a deferred obligation rather than an efficiency.

**A fully depreciated fleet delivers critical service. Finance sees little value at risk. Prepare a reconciliation.**

<details><summary>Compare your answer</summary>

Map ledger units to maintainable components, allowing many-to-one relationships. Reconcile additions, disposals and ownership. Book value reflects accounting history. Replacement funding depends on current capability, remaining life, lead time and future prices. Build a cohort forecast to reveal peaks hidden by average annual spend.

</details>

### 5.02 · Investment appraisal, NPV and sensitivity (M5-D02)

**Investment comparison**

Net present value discounts incremental cash flows and subtracts the initial outlay. Compare alternatives on consistent service boundaries. For mutually exclusive choices, examine incremental value and constraints, not just percentage return.

Actualise aussi les flux après récupération.

IAM Syllabi v2.0 pp. 12, topic 5.02

Use incremental cash flows relative to a baseline and consistent timing. NPV equals the sum of discounted net cash flows including initial investment. Positive NPV indicates that monetized benefits exceed costs at the chosen discount rate under assumptions, but does not establish feasibility. Simple payback ignores discounting and flows after payback; IRR is the discount rate at which NPV equals zero and may mislead for mutually exclusive or non-conventional cash flows. Use the organization's approved rate; real cash flows require a real rate and nominal cash flows a nominal rate. Compare risk and service constraints and run sensitivity analysis for cost, savings, timing and demand. Document benefit ownership and confidence.

**Example** · A 20k project yields 8k at year end for three years. At 5%, PV savings ≈ 21,786 and NPV ≈ +1,786. If annual savings fall to 7k, NPV ≈ −937.26. The decision depends strongly on realized savings.

**Exam trap** · A positive NPV is not permission to violate safety, service or legal constraints.

#### Inflation, consistent rates and the cost of delay

A real amount is expressed in base-date purchasing power. A nominal amount includes price changes expected at its payment date. If i is general inflation and r is a real discount rate, the consistent nominal rate is (1+r)(1+i)−1 under a uniform inflation assumption. The cross-product matters.

Suppose a service costs 10,000 in today’s money, payable in two years. Inflation is 3% and the real rate is 4%. The nominal cash flow becomes 10,000×1.03² = 10,609. The nominal rate is 1.04×1.03−1 = 7.12%. Present cost is 10,609/1.0712² = 9,245.56. In real terms 10,000/1.04² gives the same answer.

For deferral, identify the cost of operating longer, lost service, exposure and price changes as well as the benefit of paying later. Exclude sunk expenditure when choosing the next action. Retain the original baseline separately for accountability. If specialist prices rise faster than general inflation, model that relative change explicitly.

**A colleague discounts the nominal 10,609 at 4%. Which way does this bias the estimate?**

<details><summary>Compare your answer</summary>

It overstates present cost. The numerator has been inflated while the denominator removes only the real return. Division by 1.04² gives about 9,809 rather than 9,246. Check dates and price basis before debating the ranking.

</details>

IAM syllabus 5.01–5.04 and 12.02

**An investment costs 100 and returns 60 at each of two year-ends. Find the switching value at 10%.**

<details><summary>Compare your answer</summary>

The annuity factor is 1/1.1 + 1/1.21 = 1.73554. NPV is 60 × 1.73554 − 100 = 4.13. Annual net benefit must exceed 100/1.73554 = 57.62. A reduction of about 4% removes the economic margin. Test whether the evidence is accurate enough to support that narrow advantage.

</details>

### 5.03 · Budget variance, resource constraints and forecast outturn (M5-D03)

**Financial control**

Recalculate budget cost for actual output, keeping fixed costs fixed within the relevant range. Compare this with actual cost for a like-for-like variance. Then investigate mix, rates and productivity.

Recalcule le budget au volume réellement produit.

IAM Syllabi v2.0 pp. 12, topic 5.03

Build a baseline from planned activity volumes and validated unit costs. Distinguish capital and operating budgets and the actual capacity to deliver work. Track committed purchase orders, accrued costs, actual costs and forecast remaining work separately. Explain differences by volume, price, productivity, timing and scope. A favorable spending variance may arise because essential work was deferred; evaluate service and risk together with budget performance. Use estimate-at-completion to identify likely overspend before year end. Set authorized contingency for uncertainty rather than concealing unapproved scope. Update resources and cash flow forecasts, document approvals and protect mandatory work.

**Example** · A maintenance plan budgeted 100 jobs at 100 each. Actual work completed is 80 jobs costing 110 each, total 8,800. Against full budget there is 1,200 underspend, but the 80 completed jobs cost 800 more than their planned unit cost. Twenty jobs remain.

**Exam trap** · Budget underspend is not evidence of productivity without completed volume and quality.

**Budget was 100 hours at 50. Actual was 110 hours at 55. Explain the overspend without a residual.**

<details><summary>Compare your answer</summary>

Use actual quantity for the rate effect, 110 × (55 − 50) = 550. Use budget rate for the hours effect, (110 − 100) × 50 = 500. The sum equals 6,050 − 5,000 = 1,050. Compare equivalent work volume before calling extra hours inefficient.

</details>

### 5.04 · Business case, benefits ownership and verification (M5-D04)

**Business justification**

State the decision sought and credible reference option, including consequences of deferral. Explain who funds and owns delivery, who verifies benefits and when leadership should reconsider. Include a realistic do-minimum option.

Le dossier justifie la décision et son suivi.

IAM Syllabi v2.0 pp. 12, topic 5.04

Build the case around a decision, not a preferred product. State the problem, baseline, required outcomes, scope, feasible alternatives including do-minimum, mandatory constraints and evaluation criteria. Present lifecycle financial flows, uncertainty, nonfinancial effects, implementation risks, dependencies, resources and proposed governance. Define approval gates, procurement and transition approach. Assign benefit owners, baseline dates and measures before implementation; distinguish theoretical capacity released from cashable savings. Include a post-investment review date and criteria for corrective action if expected value is not achieved. Revisit the case when scope, cost or demand changes materially.

**Example** · An EAM workflow saves five minutes per job over 12,000 jobs/year: 1,000 hours of potential capacity. At 50/hour this is 50k equivalent labour value, not automatically a 50k cash saving. Verify actual adoption, volumes, quality, additional support costs and redeployment.

**Exam trap** · Time saved becomes financial benefit only under documented assumptions about avoided cost or productive redeployment.

**A project frees 600 hours at an internal rate of 60. Can the sponsor book 36,000 cash savings?**

<details><summary>Compare your answer</summary>

Track released hours, their use and the actual spending change separately. If only 100 hours replace an external contract at 80, gross avoided spend is 8,000 where invoices genuinely decrease. Assign a benefits owner and check the recurring licence and support cost before reporting net savings.

</details>

### NPV, payback and business case

**A proposed EAM improvement costs CHF 30,000 now, yields net year-end savings of CHF 9,000 for four years and has no terminal value. Use 5% discount rate. Calculate simple payback and NPV, then specify how to verify the claimed savings.**

<details><summary>Compare your answer</summary>

Payback = 30,000/9,000 = 3.33 years assuming even accrual. Discounted annuity factor = (1−1.05^−4)/0.05 ≈ 3.546. NPV ≈ 9,000 × 3.546 − 30,000 = CHF 1,914 (positive on assumptions). Verify baseline labour hours, volume and quality, whether time savings are actually redeployed or reduce cash cost, support costs, and benefits ownership. Test sensitivity to lower adoption and higher costs. No NPV result overrides mandatory compliance.

</details>

## M6 · Practice of Asset Management

### 6.01 · Case: repair versus replacement (M6-L01)

#### Recognise the decision hiding behind asset age

Age is elapsed time. Condition describes observed state. Remaining useful life estimates how long a function can continue under stated use. Economic life ends when another feasible course of action creates more value. Support life can end while the equipment is technically sound. Treat each estimate as uncertain.

Build a defendable reference case including unavoidable work and the cost of failure. Compare retention, refurbishment, substitution and replacement over a common horizon. Model residual service at the boundary, temporary cover, commissioning and training. Ask which commitment is irreversible and when the next observation could genuinely change it. Then work backwards from the last feasible transition date.

*IAM Syllabi v2.0 · 6.01 · p. 13*

**A late inspection will improve the life estimate but arrives after the last order date. Should the team wait?**

<details><summary>Check your reasoning</summary>

Only with credible bridging capacity or another way to preserve the option. Compare the cost of reserving a production slot with the loss of service if the team waits. Give a named owner the decision deadline.

</details>

In practice, identify required service and mandatory constraints before comparing options. Define a baseline and common horizon; assess reliability, condition, obsolescence, downtime, spares, cost, risk, transition and residual value. Obtain evidence from operations, engineering, finance and suppliers. Make a recommendation conditional on key assumptions and specify when to revisit it.

**Example** · A compressor can be repaired cheaply but its proprietary spares will disappear in two years. Compare repair plus contingency with replacement and shared capacity.

**Exam trap** · A technically feasible repair is not necessarily the best long-term solution.

### 6.02 · Case: competing risks (M6-L02)

#### Compare competing threats without trusting a single score

Expected monetary loss multiplies probability by consequence for a defined period. It is useful for comparable repeatable exposures but hides the severity of the worst outcome and who bears it. Equal expected losses can have very different implications for continuity or survival.

Map the affected services and shared dependencies. Identify mandatory treatment, conditions outside delegated authority and opportunities to reduce several risks together. Compare marginal risk reduction, time to protection, evidence of barrier performance and exposure during implementation. Model combinations explicitly when one intervention changes the benefit of another.

*IAM Syllabi v2.0 · 6.02 · p. 13*

**A shared spare is credited in two simultaneous recovery plans. What assumption would you challenge?**

<details><summary>Check your reasoning</summary>

Each plan assumes exclusive availability. Test concurrent demand, mobilisation time and priority rules, then provide independent cover or explicitly escalate the unserved scenario.

</details>

Prioritize interventions using agreed service requirements and risk criteria. Separate asset condition from consequences of failure. Examine uncertainty, common-cause failures and potential risk transfer. Consider temporary controls while the permanent intervention is delivered; document residual exposure and escalate unacceptable risk.

**Example** · Two assets compete for funds: a poor-condition noncritical unit and a sound but single-point-of-failure unit. The correct choice depends on risk and service evidence, not age alone.

**Exam trap** · Do not assume the largest risk matrix product automatically settles all decisions.

### 6.03 · Case: strategic alignment (M6-L03)

#### Resolve a conflict between policy and a local target

A cost target creates pressure to economise. It does not define the limits of acceptable service or who can modify a commitment. Trace the target to the approved plan, identify conflicting duties and establish which decision maker can resolve the conflict.

Develop a feasible alternative that preserves the service requirement. Document the cost of compliance, consequences of delay, stakeholder effects and any exception with expiry and review. Feed recurring conflicts back into the planning assumptions. An exception to an internal rule cannot waive an external duty.

*IAM Syllabi v2.0 · 6.03 · p. 13*

**A manager proposes deferring all low-use units to meet budget. Which units need separate attention?**

<details><summary>Check your reasoning</summary>

Identify emergency reserves and assets supporting obligatory functions. Examine consequence and applicable requirements before applying utilisation as a screening variable.

</details>

When asked to implement an EAM or reliability programme, start with the organizational outcomes and current capability gap. Define the scope, sponsor, baseline, objectives, benefits, decision rights, funding and acceptance criteria. Build a roadmap that integrates work processes, data, people and technology.

**Example** · A service wants digitized inspections; the benefit target should be faster verified readiness and improved evidence, not just more records.

**Exam trap** · Software adoption metrics alone do not measure asset management success.

### 6.04 · Case: financial business decision (M6-L04)

#### Decide which benefits belong in a financial model

A cash benefit changes a payment or receipt relative to the reference case. Capacity released is time available for other work. Avoided cost depends on a credible future need. A sunk cost is already incurred. Opportunity cost is the value of the best alternative displaced. These distinctions keep the same resource from appearing twice.

Build a bridge from an operational change to quantity, rate, timing and evidence. Ask finance to identify the budget line that will move. For redeployment, specify the additional service and measure it separately. Test adoption, ramp-up, tax assumptions where relevant and support cost. Assign an owner to verify each benefit after deployment.

*IAM Syllabi v2.0 · 6.04 · p. 13*

**Can reduced overtime and additional planned work both count?**

<details><summary>Check your reasoning</summary>

They can if documented hours are allocated once to distinct uses. Track actual payroll reduction and extra completed work, with a check that deferred defects and workload have not risen.

</details>

Use a structured investment paper with baseline, feasible options, assumptions, discounted cash flows, risks, nonfinancial criteria, implementation and benefit owners. Escalate uncertainty; a positive NPV is not permission to breach constraints. Review outcomes after commissioning.

**Example** · Compare an automated inspection station with an outsourced option using staffing, downtime, compliance, data and support costs.

**Exam trap** · Do not double count benefits that arise from the same time saving.

### 6.05 · Case: investment portfolio (M6-L05)

#### Optimise a portfolio of indivisible choices

A project ranking treats choices as independent. A portfolio must respect funding periods, mutually exclusive alternatives, shared specialists, prerequisites and benefit overlaps. With indivisible choices an attractive ratio can leave unusable capacity. A feasible combination can beat the highest ranked individual investment.

For a small case enumerate combinations. Remove those breaking a mandatory rule, resource ceiling or timing dependency. Compute incremental value against the same baseline for survivors. Add shared enablers once and subtract overlapping benefits. Test whether changes in cost, timing or demand reverse the choice. Record the displaced alternative.

*IAM Syllabi v2.0 · 6.05 · p. 13*

**A prerequisite has a negative standalone NPV. Is it irrational to fund it?**

<details><summary>Check your reasoning</summary>

It may unlock a superior combined outcome. Include its complete incremental cost and compare the feasible package against the best alternative, with explicit acceptance and cancellation points.

</details>

Budget limits require comparison across competing proposals. Establish mandatory interventions first, rank discretionary options using value, risk and service contribution, then consider dependencies and delivery capacity. A project may be valuable but infeasible this year. Reassess the portfolio when assumptions or priorities change.

**Example** · Bundle inspection system improvements with a data migration rather than funding an incompatible replacement in isolation.

**Exam trap** · A high individual project score does not guarantee portfolio optimality.

### 6.06 · Case: EAM implementation and change (M6-L06)

#### Measure capability through a complete work cycle

Change delivers value through changed behaviour. Software installation, data loading and attendance are outputs. Demonstrated capability means that the intended roles can deliver and recover the service under realistic conditions. Adoption can be high while the workflow still creates hidden rework.

Select an ordinary and an exceptional transaction. Follow initiation, authorisation, execution, evidence, reconciliation and handover. Record where staff need extra help, how they recover after interruption and whether a second shift can repeat the result. Set acceptance criteria before observing the pilot. Provide a reversible decision point and a route to report problems.

*IAM Syllabi v2.0 · 6.06 · p. 13*

**Every order is closed in the new tool but crews keep a separate spreadsheet. What do you investigate?**

<details><summary>Check your reasoning</summary>

Observe which decision still depends on the spreadsheet. Test access, field meaning, timing and trust. Reconcile conflicting records before discontinuing either route, then measure whether the workaround actually disappears.

</details>

Map as-is and to-be workflows; identify decisions, interfaces, controls and role impacts. Establish sponsor and product owner, phased implementation, user acceptance testing, training, data reconciliation and rollback. Measure adoption and actual outcomes. Distinguish configuration defects from process or training problems.

**Example** · Pilot a digital inspection workflow on synthetic data before authorized production rollout.

**Exam trap** · A local administrator's permissions are defined by organizational governance, not by training attendance.

### 6.07 · Case: whole-life value (M6-L07)

#### Choose a fair denominator for value

Value depends on the service, time and people affected. A low purchase price can imply short replacement cycles. A low cost per job can conceal omitted work. Define a functional unit such as a year of specified coverage, including response time and quality. State whose costs and benefits enter the analysis.

Model changes in operating effort, resource use, disposal and downtime alongside investment. For unequal lives, use a common service horizon with defensible renewals and residual values. Annual equivalents are most informative where repetition and comparable service are credible. Show impacts that cannot be traded against cost as explicit constraints.

*IAM Syllabi v2.0 · 6.07 · p. 13*

**A repairable unit has a ten-year design life but consumables are guaranteed for five years. Which horizon should be used?**

<details><summary>Check your reasoning</summary>

Keep a common planning horizon, model five-year loss of support as a scenario, and seek enforceable supply or an approved alternative. Design life alone does not establish ten years of service.

</details>

Translate nonfinancial service outcomes into explicit criteria and compare alternatives over a consistent horizon. Use cost models with sensitivity, then assess compliance and residual risk. Avoid transferring cost from maintenance to operations or risk to another department merely to improve local KPIs.

**Example** · A shared inventory reduces stock value but may increase delivery delay; evaluate total service effect.

**Exam trap** · Local savings are not automatically organization-wide value.

### 6.08 · Case: failure investigation (M6-L08)

#### Build an investigation around rival explanations

Distinguish a symptom, a physical failure mechanism and the organisational conditions that permitted it. Preserve evidence and build a chronology before causal interpretation. A cluster after maintenance can reflect a genuine intervention effect, changed utilisation, altered detection or a reporting campaign.

State what observation each explanation predicts. Compare affected and unaffected equipment with similar exposure, check timestamps, parts batches and changed definitions. Identify evidence that would contradict the leading hypothesis. Choose a control acting on the mechanism and define a follow-up window in operating cycles, with a second indicator for unintended effects.

*IAM Syllabi v2.0 · 6.08 · p. 13*

**Training was repeated and failures stopped during a seasonal shutdown. What can be concluded?**

<details><summary>Check your reasoning</summary>

Completion is documented. Effectiveness under exposure remains unknown. Review behaviour and comparable operating cycles when service resumes before closing the effectiveness check.

</details>

Secure the situation and preserve evidence through authorized processes. Identify failure mode, direct causes, contributing factors and underlying organizational causes. Select corrective actions that address causal mechanisms; assign ownership and verify effectiveness. Share learning across relevant asset classes.

**Example** · Repeated premature failures may result from an unsuitable cleaning process, inconsistent acceptance criteria or poor supplier quality, not just individual error.

**Exam trap** · Replacing the failed part is not necessarily eliminating the root cause.

### 6.09 · Case: migration and data quality (M6-L09)

#### Decide whether information is trustworthy enough to switch systems

Migration has three distinct questions. Did the intended records arrive, did their meaning survive, and can the organisation make the same valid decisions? Record totals answer only a small part of the first question. A date may arrive unchanged and acquire a different meaning through time zones or field mapping.

Define acceptance by decision criticality. Reconcile identifiers in both directions. Check parent-child relationships, units, effective dates, attached evidence, user rights and transaction history. Recreate an operational report and inspect unexpected differences. Track changes after extraction and prove that recovery does not lose them. Assign a decision owner for each unresolved exception.

*IAM Syllabi v2.0 · 6.09 · p. 13*

**A source and target both list 100 items and disagree on the identities of two. Is 100% completeness established?**

<details><summary>Check your reasoning</summary>

No. Compare the actual sets and decision effects. Investigate missing and unexpected identities, especially their linked work, before accepting a scope or proposing a controlled partial cutover.

</details>

Define required fields and authoritative sources before migrating. Profile data, map keys and units, deduplicate using verified rules, transform and validate, reconcile counts and exceptions, obtain sign-off and control cutover. Retain traceability and rollback. Monitor quality after migration.

**Example** · A register has duplicate serial numbers and conflicting parent-child relationships. Resolve identity with physical verification and approved mappings.

**Exam trap** · A successful file import does not demonstrate correct relationships or maintenance schedules.

### 6.10 · Case: supplier failure (M6-L10)

#### Manage the service before pursuing the contract remedy

The consequence of supplier failure depends on usable reserves, consumption, alternatives and restoration time. A contractual penalty can compensate some cost without protecting capability. Distinguish immediate continuity, recovery of the existing supplier and longer-term sourcing strategy.

Verify accessible stock and protected demand. Calculate when alternatives must be activated, including approval and acceptance. Compare temporary redistribution, qualified substitutes, repair capacity and new supply. Agree early evidence such as inspected output and transport confirmation, not only a promised date. Maintain decision records and review concentration risk after recovery.

*IAM Syllabi v2.0 · 6.10 · p. 13*

**Two distributors cite different lead times but use one manufacturer. Is this independent sourcing?**

<details><summary>Check your reasoning</summary>

Map upstream facilities, tooling and logistics. It may diversify transport or local stock while retaining a common production failure. Test the specific disruption the arrangement is intended to withstand.

</details>

Review contracted obligations, actual performance and business impact. Contain immediate risk, notify the supplier, investigate root causes and enforce corrective action. Evaluate continuity options, inventory, second sourcing, contract remedies and exit arrangements. Maintain evidence and verify future performance.

**Example** · An approved repair provider repeatedly misses turnaround targets, reducing fleet availability.

**Exam trap** · A penalty payment is not a substitute for restoring service capability.

### 6.01 · Judgement: retain, refurbish or replace (M6-D01)

#### Plan the handover before deciding what to retire

*Diploma · IAM Qualifications Syllabi v2.0, 6.01, p. 13 · original Diploma scenario*

The service needs a working test facility for two more years. A refurbishment costs CHF 40,000 and lasts exactly that long. A new bench costs CHF 90,000 and should last six years. At closure the old bench has no recovery value. Both routes meet the duty, have equal running costs and have no other end costs. Use zero discount in this exercise. Comparing one year of each asset would assume a buyer or user for the unused years.

Start with the exit decision. Write R for the cash actually recoverable on sale after removal and transport, in thousands of francs. Buying new costs 90 − R over the service period. Refurbishment costs 40. They tie when 90 − R = 40, hence R = 50. A resale estimate based on remaining accounting life may be very different from an enforceable purchase offer. En français, la valeur comptable ne garantit aucun encaissement.

Before signing either offer, identify when the current facility may be released. Allocate interim testing, witness acceptance under representative demand, reconcile instruments and records, and retain fallback until the service owner agrees the transfer. Assign responsibility for removal and close out outstanding maintenance and information obligations at retirement.

**The dealer offers 55 net at closure. Transition to the new bench alone requires cover costing 8. What changes? **

<details><summary>Check your reasoning</summary>

Buying now costs 90 + 8 − 55 = 43. Refurbishment costs 40. The earlier resale threshold rises to 58. Prefer refurbishment under these assumptions, conditional on support through closure. Reopen the case if the site stays open or the dealer changes the offer. Keep the two-year service constraint visible.

</details>

**Replacement timing**

Rebuild the short scenario with sale proceeds, exit cost and stranded commitments. Compare to the long scenario using equivalent service. Repeating an asset cycle after site closure would assume a service nobody needs.

La fermeture change la valeur terminale.

IAM Syllabi v2.0 pp. 13, topic 6.01

Begin with a comparable service requirement and mandatory constraints. Separate the remaining technical life from depreciation, and determine whether repair restores function or merely postpones an obsolescence issue. Compare forward cash flows, expected downtime, spare support, transition and residual risk. Record which assumptions would reverse the recommendation. When evidence is weak, consider a condition survey or staged investment before committing irreversible capital. The decision owner must accept residual risk and set a review trigger.

**Example** · A repair costs 12k now and 8k/year for three years; replacement costs 30k and 1k/year. Undiscounted totals are 36k and 33k. Replacement looks better only if service is equivalent and support, transition and safety requirements are satisfied.

**Exam trap** · Do not ignore the future cost of retaining an asset just because it has already been paid for.

**A refurbishment costs 40 for two more years. Replacement costs 90 for six. Decide at zero discount.**

<details><summary>Compare your answer</summary>

Annualised capital is 20 versus 15 for repeatable equivalent service. But a site closing in two years changes the boundary. With no resale, replacement consumes 90 over the decision horizon. Seek the closure decision, residual proceeds, transition costs and service evidence before recommending.

</details>

#### The last responsible purchase date

An emergency fleet loses vendor support at the end of month 24. Procurement takes 5 months, delivery 9, qualification 3 and transition 2. Stages are sequential. No extension is signed. When would you commit if the board requires a two-month reserve? Identify the evidence that could change your plan.

<details><summary>Reasoning and changed assumptions</summary>

Work backwards. The chain takes 5 + 9 + 3 + 2 = 19 months. Readiness is required by month 24 − 2 = 22, so authorise procurement by month 3. This is a latest start, not a financial optimum. Have engineering confirm remaining life, purchasing validate lead times and operations witness acceptance before release. Compare an approved support bridge with earlier renewal on the same service horizon.

Qualification now takes six months. The chain grows to 22 months. Start immediately to keep the reserve, or secure a validated bridge. A letter expressing interest in support is weak evidence. En français, la marge protège la date de mise en service, pas seulement la livraison.

[IAM syllabus v2.0 · M6 · p. 13](https://theiam.org/media/1387/iam-qualifications-syllabi-ver-20.pdf#page=13)

</details>

### 6.02 · Judgement: prioritizing competing risks (M6-D02)

#### Decide whether an independent reserve is worth funding

*Diploma · IAM Qualifications Syllabi v2.0, 6.02, p. 13 · original Diploma scenario*

Two branches share a network. An outage of that network disables both in 2% of shifts. When the network works, each branch independently fails in 10% of shifts. The service loses both branches either through network loss or through two local failures with the network intact. Those paths cannot occur together in this model. Their combined probability is 0.02 + 0.98 × 0.10 × 0.10 = 0.0298.

The service owner sets a fictional tolerance of at most 1% of shifts with total loss. Adding a third branch to the same network leaves a lower bound of 2%, even with perfect local operation. A truly independent reserve unavailable on 20% of shifts would reduce the joint probability to 0.0298 × 0.20 = 0.00596, or 0.596%. This assumes the reserve has enough capacity and activates in time. A reserve that operates only during working hours needs a separate model by shift.

Verify independence by tracing utilities, access, decision authority and staff. Witness a timed exercise with the normal route unavailable. Record unmet demand and the uncertainty around the estimates. Keep interim cover and a named review date while gathering evidence. Une dépendance commune peut annuler le bénéfice attendu de la redondance.

**The reserve uses the same network after all. On working-network shifts its independent local failure probability is 20%. Can management keep the original recommendation?**

<details><summary>Check your reasoning</summary>

No. Total loss now has probability 0.02 + 0.98 × 0.10 × 0.10 × 0.20 = 0.02196, or 2.196%. This exceeds the stated tolerance. Escalate the gap and compare a separate communication route with alternative cover. A revised probability alone is no protection.

</details>

**Common cause**

Independence is a claim about conditional behaviour. Trace power, staff, access and upstream suppliers. Model the shared event once and calculate the remaining branches conditionally to avoid double counting.

Cherche ce qui peut neutraliser les deux secours.

IAM Syllabi v2.0 pp. 13, topic 6.02

When resources are limited, compare specific risk scenarios under common criteria rather than comparing equipment ages or generic risk scores. First identify mandatory actions and intolerable exposures requiring containment. Then evaluate expected risk reduction, urgency, control effectiveness, service dependencies and resource requirements. A deferral needs an owner, documented residual risk and review deadline. Consider whether one action removes a common cause affecting several assets. Do not equate an inexpensive control with a low priority: high risk reduction per resource may be decisive.

**Example** · One overdue statutory verification and three cosmetic repairs compete for a specialist. Preserve mandatory verification or arrange an authorized alternative; defer cosmetic work according to the consequences of delay.

**Exam trap** · A high numerical risk score is not authority to breach a mandatory constraint elsewhere.

**A low-frequency outage threatens the only fallback facility. Frequent small failures dominate the incident count. Allocate the next investigation.**

<details><summary>Compare your answer</summary>

Identify whether primary and fallback can be lost together. Compare service consequences against tolerance and determine whether any immediate escalation is required. Frequency rankings obscure single points of failure. Preserve a separate improvement stream for recurring losses and document the consequence of delaying it.

</details>

#### The common power feed

Two dispatch consoles each have a 10% probability of failure during a shift conditional on site power working. Assume conditional independence. A power outage with probability 2% disables both. Estimate the probability of losing both and identify a useful control.

<details><summary>Reasoning and changed assumptions</summary>

Separate mutually exclusive paths. Power loss contributes 0.02. With power available, both fail with probability 0.10 × 0.10 = 0.01. Weight by 0.98 for power available. Total = 0.02 + 0.98 × 0.01 = 0.0298 or 2.98%. A third identical console still shares the power path. Investigate independent supply and test switchover under representative load.

A shared network is discovered. The original 2.98% is conditional on the old model. Map dependencies and estimate joint outages before ranking options. En français, la redondance matérielle ne supprime pas une cause commune.

[IAM syllabus v2.0 · M6 · p. 13](https://theiam.org/media/1387/iam-qualifications-syllabi-ver-20.pdf#page=13)

</details>

### 6.03 · Judgement: policy conflict and strategic alignment (M6-D03)

#### Expose the missing denominator in a service plan

*Diploma · IAM Qualifications Syllabi v2.0, 6.03, p. 13 · original Diploma scenario*

A city promises an immediate reserve of 20 deployable vehicles at all times. Procurement promotes high fleet utilisation. The plan lists 100 vehicles, of which eight are in scheduled maintenance. The remaining vehicles meet the required specification and have crews. The planning team treats every parked vehicle as spare capacity.

Translate the commitment into a constraint on assignments. Start with the owned fleet, remove unavailable units and protect the required reserve. That leaves 100 − 8 − 20 = 72 vehicles for routine work. Routine commitment is 72% of the owned fleet or 72 ÷ 92 = 78.26% of deployable vehicles. Comparing those percentages without their bases would reward a change of definition. Vérifie le parc réellement mobilisable au moment critique.

Use the policy to justify why reserve comes first. The strategy can combine staggered maintenance and shared cover under stated response conditions. The asset plan names dates, budgets and people for the maintenance windows. Dispatch confirms the actual reserve before assigning work. The executive owning both targets resolves any conflict outside local authority. Validate the plan during peak demand and review missed responses as well as utilisation.

**A manager proposes sending 78 vehicles because the daily average has been adequate. Six additional vehicles are promised within 24 hours. What evidence would permit dispatch now?**

<details><summary>Check your reasoning</summary>

Only 92 − 78 = 14 remain immediately, leaving a gap of six. A future delivery cannot meet an immediate commitment. Confirm six suitable and staffed vehicles available now, reschedule assignments or use the authorised escalation route. Check that sharing does not breach the other district’s promise.

</details>

**Policy conflict**

Quantify what reserve the response target needs. Present the conflict to the owner of the objectives. Agree a compatible utilisation measure and review actual mobilisation, including what happens during maintenance.

Deux indicateurs peuvent pousser en sens opposés.

IAM Syllabi v2.0 pp. 13, topic 6.03

When departmental targets conflict, identify the organizational outcome and the decision rights specified in policy. A maintenance saving can increase operating downtime, or a procurement saving can increase spare dependence. Construct options with common boundaries and a transparent account of transferred costs and risks. Escalate unresolved trade-offs to authorized governance rather than letting each department optimize locally. Translate the decision into revised asset plans, funding and measurable outcomes. If repeated conflicts occur, examine whether the policy, SAMP or incentive system is defective.

**Example** · Procurement is rewarded for purchase savings while operations is penalized for downtime. Establish joint lifecycle and service criteria before the next tender, and track actual support performance.

**Exam trap** · Local KPI improvement can reduce enterprise value.

**Local policy rewards utilisation above 95%. Corporate strategy promises rapid surge response. Resolve the conflict.**

<details><summary>Compare your answer</summary>

Define the surge scenario and minimum spare capacity. If 20 of 100 units must remain deployable, sustained commitment above 80 undermines that reserve absent extra supply. Put both measures before the accountable authority, revise incentives and test surge readiness under actual staffing constraints.

</details>

#### Buying availability

Policy requires at least 98% availability over 1,000 scheduled hours. Offer A costs CHF 70k with 30 hours down, B costs 80k with 16 hours down. A standby service costs 6k and recovers 12 of A’s lost hours. Compare combinations using the lowest compliant cost. Assume the contract counts standby as available and all other outcomes match.

<details><summary>Reasoning and changed assumptions</summary>

The loss allowance is (1 − 0.98) × 1,000 = 20 hours. A fails. A with cover costs 76k and loses 30 − 12 = 18 hours. B costs 4k more and loses 16 hours. Recommend A with cover subject to evidence of response time and capacity. Assign the service owner to reconcile downtime and standby records each period.

If standby overlaps normal operations for five of the twelve hours, only seven are recovered. Loss becomes 23 hours and B is the only admissible offer. En français, vérifie les heures réellement récupérées avant de comparer les prix.

[IAM syllabus v2.0 · M6 · p. 13](https://theiam.org/media/1387/iam-qualifications-syllabi-ver-20.pdf#page=13)

</details>

### 6.04 · Judgement: finance and business consequences (M6-D04)

#### Find the minimum saving that makes a business case credible

*Diploma · IAM Qualifications Syllabi v2.0, 6.04, p. 13 · original Diploma scenario*

Finance challenges the three-year digital work order proposal. Implementation consumes CHF 10,000 today. The annual support bill is CHF 8,000. Each cancelled overtime hour saves CHF 60. The discount rate is 10% per year, flows occur at each year end and there is no resale value. How much avoided expenditure must the sponsor substantiate?

Let h be annual paid overtime hours genuinely removed. Annual net cash is 60h − 8,000. Each annual franc is worth 1 ÷ 1.10 today for year one, 1 ÷ 1.10² for year two and 1 ÷ 1.10³ for year three. Their sum is 2.486852. At break-even, (60h − 8,000) × 2.486852 = 10,000. Divide by the factor, add support, then divide by 60. The result is about 200.35 hours per year. For identical whole hours every year, require at least 201.

Compare payroll lines with the same service volume and mix, identify who authorises the cancelled shifts and test whether the same hours reappear as agency labour. Record additional work done with released staff time separately. Une capacité libérée devient une économie de trésorerie seulement si une dépense disparaît.

**Only 180 hours are avoidable each year. Under the same assumptions, what is the most the organisation could pay up front for a nonnegative cash NPV?**

<details><summary>Check your reasoning</summary>

180 × 60 = 10,800. Deduct 8,000 to leave 2,800 annually. Multiply by 2.486852 to get about CHF 6,963.19 today. The original investment exceeds that ceiling. A service improvement could still justify a separately documented decision if the responsible authority accepts the extra cost.

</details>

**Financial judgement**

Identify which payment ceases, its timing and its evidence. Released effort may serve additional demand without reducing the wage bill. Record that capacity outcome separately and avoid charging it twice.

Cherche la facture qui disparaît.

IAM Syllabi v2.0 pp. 13, topic 6.04

Present investment options using incremental cash flows and service impacts; distinguish capital expenditure, operating expenditure, cash savings and noncash accounting effects. Assess both the base case and credible adverse assumptions. Where a benefit is staff time, establish whether it releases cash, increases capacity or improves service. If the preferred option exceeds budget, investigate staged delivery, alternative funding and consequences of delay. Make the decision explicit: approve, reject, defer or request evidence. Name benefit owners and post-investment review dates.

**Example** · A digital workflow costs 18k and releases 600 hours per year. At 45/hour the equivalent capacity value is 27k, but it does not automatically reduce payroll. Determine actual avoided overtime or redeployed work before claiming savings.

**Exam trap** · Do not report a theoretical capacity gain as realized cash.

**A proposed closure saves 120 annually but adds 70 in logistics and 30 in contractor support. Transition costs 60. Evaluate a three-year horizon.**

<details><summary>Compare your answer</summary>

Net annual benefit is 20. Simple payback equals the horizon. At any positive discount rate, the three delayed receipts are worth less than the immediate cost. Check residual obligations and service impact. A local cost-centre improvement may still destroy enterprise value.

</details>

#### Released hours and cash

A digital work order saves 600 hours per year. Of these, 200 eliminate paid overtime at CHF 60 per hour. The remaining staff stay on payroll. Annual support costs CHF 8,000 and implementation costs CHF 10,000 today. Is there a positive cash case over three years at 10% with year-end flows and no residual value?

<details><summary>Reasoning and changed assumptions</summary>

Avoided cash = 200 × 60 = 12,000. Net annual cash = 12,000 − 8,000 = 4,000. Present values = 4,000/1.1 + 4,000/1.21 + 4,000/1.331 = 3,636.36 + 3,305.79 + 3,005.26. Rounded total from unrounded terms = 9,947.41. Net present value = −52.59 CHF. Keep the 400 hours in a separate capacity ledger. Validate overtime against payroll and measure the backlog effect separately.

One more avoided overtime hour per year adds 60 × 2.48685 ≈ CHF 149.21. The result changes sign. Ask for payroll evidence before claiming the benefit. La rentabilité dépend ici d’une hypothèse très fragile.

[IAM syllabus v2.0 · M6 · p. 13](https://theiam.org/media/1387/iam-qualifications-syllabi-ver-20.pdf#page=13)

</details>

### 6.05 · Judgement: investment portfolio constraints (M6-D05)

#### Convert a demand forecast into a commitment date

*Diploma · IAM Qualifications Syllabi v2.0, 6.05, p. 13 · original Diploma scenario*

A workshop handles up to 140 comparable jobs each month. Its demand data contain only completed orders. A full workshop can finish 140 while requests accumulate, so a forecast built on completions alone can conceal the need for capacity. Reconcile requests received, withdrawals, transfers and opening and closing queues. Separate a one-off campaign from recurring growth and check which jobs consume unusually long bench time.

This month there are 100 new jobs. Under a high scenario the monthly requirement grows by five jobs each month. In month m the arrival volume is 100 + 5m. Capacity is reached at m = (140 − 100) ÷ 5 = 8. Demand exceeds capacity at month 9. New capacity must be accepted by the start of month 9. If approval to acceptance takes four months, commit by the start of month 5. These dates assume uniform loads, no existing backlog and no reserve requirement.

Test the alternative of leased capacity while confirming growth. Compare whole costs, delivery slots and dependencies with other capital projects. Report the cost and service impact of waiting. Refresh the forecast against actual requests before the order date, assigning the review to a named planner. La demande refusée ou différée reste invisible dans les seuls travaux terminés.

**The board reserves 10 jobs of monthly capacity for emergencies. What is the new commitment date, and what if growth is only two jobs each month?**

<details><summary>Check your reasoning</summary>

Routine capacity falls to 130. At five additional jobs per month, the first excess occurs in month 7, so commit by month 3. At two, capacity is reached in month 15 and breached in month 16. Commit by month 12 in that scenario. Preserve the earlier option while the growth rate remains uncertain.

</details>

**Portfolio judgement**

Build combinations subject to funding, outage, mandatory work and dependencies. Compute aggregate incremental value after interaction effects. A ratio ranking can leave resources unused or omit enabling projects.

Le meilleur projet isolé peut bloquer le meilleur ensemble.

IAM Syllabi v2.0 pp. 13, topic 6.05

Build a portfolio from service obligations, strategic contribution, risk reduction and investment returns. Remove infeasible options or redesign them before ranking. Check dependencies, competent labour, procurement lead times and funding in each period; two individually attractive projects can compete for the same outage window. Consider risk of deferral and opportunity cost. Use scenario analysis to understand how funding or demand changes priorities. Establish approval gates, baseline and review process. An optimizer or scorecard is decision support, not a substitute for governance.

**Example** · Three optional projects have positive NPV, but only one can use the annual outage. Select the combination and timing with highest feasible value, considering dependencies and consequences of postponement.

**Exam trap** · Ranking projects independently does not necessarily optimize a constrained portfolio.

#### A portfolio that can actually run

Budget CHF 100k. Mandatory renewal M costs 30k. Data platform P costs 25k and has NPV −10k. Analytics A costs 45k, NPV +55k and requires P. Stock optimisation S costs 50k, NPV +39k. Benefits are incremental and independent where feasible. Which package maximises NPV? Ignore the common value of M.

<details><summary>Reasoning and changed assumptions</summary>

After M, capacity is 70k. Feasible discretionary choices are nothing (0), P (−10), S (+39), P+A (+45). P+S costs 75 and A alone cannot operate. Approve M+P+A, conditional on platform acceptance before analytics. Do not subtract investment twice because NPV already includes it. Track actual adoption and forecast accuracy.

If delay reduces the value of A by 8k, P+A falls to 37k. S now wins at 39k. An adverse shift over 6k reverses the ranking. Le coût d’opportunité est la valeur du meilleur ensemble abandonné.

[IAM syllabus v2.0 · M6 · p. 13](https://theiam.org/media/1387/iam-qualifications-syllabi-ver-20.pdf#page=13)

</details>

#### Diploma case conference · constrained renewal

A fictional emergency fleet relies on one test facility. A new facility costs 75 and gives gross present benefits of 108. A mobile service costs 45 and gives 68. A data repair project costs 30 and gives 44 if it can be delivered. The budget is 80. The first two options are mutually exclusive. Benefits use the same horizon and currency unit.

Compute net values. The new facility yields 33, the mobile service 23 and the data project 14. Mobile plus data costs 75 and returns 37 net when benefits are additive. That beats the new facility by four. The result changes if both proposals count the same avoided downtime. Verify source-level benefit definitions.

Now add evidence. Mobile support depends on the same utility as the failing site. Data changes need scarce staff also needed for mobilisation. Before recommending, establish whether a common outage breaches continuity requirements and load the specialist calendar. Document the option foregone, escalation authority, retained exposure and recovery plan.

Second decision round • In the same case, an unplanned loss of the central utility makes both the existing facility and mobile service unavailable. The fixed proposal has a separately verified utility. The board requires continuity during this specific event. Before comparing financial rankings again, decide which proposals are feasible. The mobile package must be redesigned or excluded until it demonstrates an independent capability. A penalty clause may compensate a financial loss but does not restore service. The fixed proposal still needs its own acceptance evidence.

Third decision round • The supplier offers a separate power arrangement at a present cost of 5. Assume the integration issue has been resolved and the earlier overlap of 6 still applies. Recalculate both the capital ceiling and the net value. Cost becomes 45 + 30 + 5 = 80, exactly the budget. Net value becomes 37 − 6 − 5 = 26. The fixed proposal remains at 33. If utility independence fails a witnessed test, the mobile alternative is infeasible regardless of the arithmetic. If the test succeeds, record why the extra seven units of expected net value are or are not decisive.

Write a one-page recommendation • Separate what is known, what is assumed and what could reverse the decision. Include the service criterion, a dated cost comparison, unpriced consequences, delegated approval, accountable benefit owner and a review trigger. A strong answer identifies the risk of losing data repair funding when choosing the fixed facility. Explain whether data repair can be deferred and who accepts the residual exposure. If both projects turn out to be mandatory, neither initial package is adequate without a revised funding or scope decision.

En français • Vérifie d’abord les exigences éliminatoires. Déduis ensuite les gains comptés deux fois et les coûts supplémentaires. Termine par une recommandation conditionnelle qui précise la preuve attendue et l’autorité de décision. La grille proposée sert à structurer ton raisonnement personnel. L’examen IAM reste un QCM.

**If the combined package includes six units of duplicated benefit and all options remain feasible, which economic recommendation survives?**

<details><summary>Compare your answer</summary>

Subtract the duplicated six once. Combined net value falls to 31. The fixed facility yields 33 and now leads by two. Escalate uncertainty of that order of magnitude and confirm operational acceptance criteria before seeking approval.

</details>

IAM syllabus 6.01–6.10 and 11.02

**With budget 10, A costs 6 for benefit 10, B costs 5 for 8 and C costs 5 for 8. Projects are indivisible and independent.**

<details><summary>Compare your answer</summary>

A has the highest benefit per unit of budget but leaves four unusable units. B plus C returns 16. Enumerate feasible combinations and check resource and dependency constraints. Use comparable present benefits throughout. Re-evaluate the feasible set when a mandatory project appears.

</details>

### 6.06 · Judgement: EAM implementation and organizational change (M6-D06)

#### Decide who is ready for a change in decision rights

*Diploma · IAM Qualifications Syllabi v2.0, 6.06, p. 13 · fictional HxGN EAM implementation*

A digital inspection project moves the approval of exceptions from a central planner to shift leads. The team has configured the screens, tested transactions and trained day staff. Night crews still telephone the former planner. Ask what organisational capability is changing. Approving a record can involve delegated judgement, access to evidence and authority to act on an exception. A login test exercises only part of that capability.

Draw up a before-and-after decision list. For each exception, name who decides, what evidence they see, where authority ends and who handles a disputed case. Obtain explicit delegation through the local process. Ask staff on both shifts to explain their reasoning on the same anonymised cases, including an incomplete record and an out-of-scope request. Compare each decision with a pre-agreed reference and investigate disagreements.

Define release conditions and a fallback before the trial. A service lead might require all critical cases to be referred correctly on every shift and an independently reconciled queue after fallback. These are local choices. Recheck unauthorised overrides, time to resolution and repeat cases after rollout. Une habilitation informatique et une délégation de décision sont deux preuves distinctes.

**All routine cases pass. A night lead correctly refuses an exception, but no authorised reviewer is available until the next day. Is the change ready for a round-the-clock service requiring immediate review?**

<details><summary>Check your reasoning</summary>

The operator acted correctly and the service still failed. Remedy the escalation rota or retain a verified alternative route, then retest the same scenario across a handover. Avoid training the operator to bypass the boundary. The owner should approve rollout only when the full decision chain works.

</details>

**Change judgement**

Follow real exceptions and compare task design, permissions, available time and incentives. Ask users to demonstrate the missing decision path. Test the change with the people who face the constraint.

Comprends le travail réel avant de former à nouveau.

IAM Syllabi v2.0 pp. 13, topic 6.06

Start by observing actual work and interviewing users; map current and future workflows, decision rights, data and interfaces. Define requirements and acceptance scenarios before configuring software. Establish configuration control, segregated environments and authorized changes. Pilot representative cases including exceptions and failed transactions, reconcile imported data, train users and define cutover criteria and fallback. Measure adoption and delivered outcomes, not only logins or completed training. Address root causes of workarounds and assign operational ownership after project closure.

**Example** · An RFID pilot identifies equipment correctly in normal use but duplicates transactions when connectivity returns. Include offline/retry and reconciliation tests before production approval; preserve traceability and process fallback.

**Exam trap** · A successful demonstration is not representative acceptance testing.

**EAM adoption is 98% by logins. A shadow spreadsheet still determines priorities. Design a diagnostic.**

<details><summary>Compare your answer</summary>

Sample decisions from initial report to resource allocation. Compare transaction times, overrides and user observations. Identify missing fields, permissions and workarounds. Pilot a corrected workflow with the affected shifts, verify decision accuracy and maintain a controlled recovery route before retiring the parallel process.

</details>

#### Offline work-order replay

A fictional HxGN EAM pilot has 120 distinct signed completions. A disconnected device retries ten messages. The target shows 130 rows and 120 distinct source event IDs. How do you decide whether to release?

<details><summary>Reasoning and changed assumptions</summary>

Reconcile business events and consequences separately. Ten excess rows follow from 130 − 120, but distinct counts cannot prove that the correct 120 events arrived. Compare ID sets and payloads, then check status transitions, labour postings, parts issues and PM dates. Require a reproducible retry test with a stable event identifier, one intended effect and a controlled exception path. Retain the prior process until the owner witnesses recovery.

Identical retries now update one row but stock is debited twice. Keep the gate closed. Trace downstream transactions and reconcile inventory before accepting. En français, une seule ligne visible ne garantit pas une seule opération métier.

[IAM syllabus v2.0 · M6 · p. 13](https://theiam.org/media/1387/iam-qualifications-syllabi-ver-20.pdf#page=13)

</details>

### 6.07 · Judgement: whole-life value and sustainability (M6-D07)

#### Identify the value judgement that changes the preferred option

*Diploma · IAM Qualifications Syllabi v2.0, 6.07, p. 13 · original Diploma scenario*

Two feasible depot locations meet the same minimum service requirement over the planning period. Whole-life cost and disruption to neighbours matter. The board converts each criterion into an agreed 0–100 preference scale with higher scores better. Option A scores 90 for cost and 40 for neighbourhood impact. B scores 80 and 70. Before weighting, check what the endpoints mean. A ten-point difference must represent a meaningful change in preference within that scale.

Let w be the share assigned to neighbourhood impact, between zero and one. The cost weight is 1 − w. A earns 90(1 − w) + 40w = 90 − 50w. B earns 80(1 − w) + 70w = 80 − 10w. Subtract B from A to get 10 − 40w. At w = 10 ÷ 40 = 0.25 the options tie. Below that A wins. Above it B wins.

The calculation assumes these preferences can be traded and added. Ask whether any impact is a binding limit, whether the same disturbance has already been counted in cost, and whose views determined the scales. Report the crossover and uncertain scores with the cost and impact evidence in original units. Un poids traduit un arbitrage collectif, pas une constante scientifique.

**What happens at weights of 20% and 30%? A later review sets a mandatory minimum of 50 on the neighbourhood scale.**

<details><summary>Check your reasoning</summary>

At 20%, A earns 80 and B earns 78. At 30%, A earns 75 and B earns 77. With the new minimum, A’s score of 40 is inadmissible. Evaluate feasible B or redesign A before comparing preferences again.

</details>

**Value judgement**

Show the crossover and the parties affected. Ask whether community impact is a tradable preference or a constraint. Document the selected weights and uncertainty rather than treating a weighted score as objective fact.

Identifie le poids qui inverse la décision.

IAM Syllabi v2.0 pp. 13, topic 6.07

Define service, horizon and stakeholder outcomes; screen mandatory requirements. Compare lifecycle costs, risk exposure, environmental impacts and service quality in explicit units. If using multi-criteria scoring, normalize scales, justify weights, prevent double counting correlated criteria and run sensitivity analysis. A ranking that changes under small plausible weight adjustments is not robust. Include transition and disposal effects, supplier dependencies and changes in future demand. Present residual uncertainty and the rationale for the preferred option to decision authority.

**Example** · A repair option has lower embodied material demand but higher operating energy and downtime. Compare impacts over the equivalent service horizon rather than declaring either option automatically sustainable.

**Exam trap** · Low carbon at acquisition does not establish lowest lifecycle impact.

**A recyclable design needs more energy in use. Compare it with the incumbent.**

<details><summary>Compare your answer</summary>

Choose a functional unit such as 1,000 fulfilled requests. Include materials, transport, operation and retirement on the same boundary. If production saves 500 kg CO₂e and operation adds 0.1 kg per request, the advantage disappears after 5,000 requests before other impacts. Test actual utilisation and avoid counting recycling credits twice.

</details>

#### Value of making repairs possible

Compare two equal-service options over four years with zero discount for this exercise. Sealed units cost CHF 50k now and 9k per year, disposal 6k. Repairable units cost 65k now and 6k per year, disposal 2k and a guaranteed 4k resale receipt. Which wins and what might reverse the result?

<details><summary>Reasoning and changed assumptions</summary>

Use a common boundary. Sealed = 50 + 4 × 9 + 6 = 92k. Repairable = 65 + 4 × 6 + 2 − 4 = 87k. Saving = 5k. Verify that disposal and resale relate to different components, and confirm the guarantee terms. Track waste and service continuity separately unless valued consistently. Avoid counting resale twice as a circularity credit.

A training package costs 6k up front. The repairable option now costs 93k. Reassess non-financial value against the incremental 1k and check whether training serves more than one project. Un transfert de charges ne crée pas une économie.

[IAM syllabus v2.0 · M6 · p. 13](https://theiam.org/media/1387/iam-qualifications-syllabi-ver-20.pdf#page=13)

</details>

### 6.08 · Judgement: failure investigation and recurrence (M6-D08)

#### Separate the effect of a revised task from a change of material

*Diploma · IAM Qualifications Syllabi v2.0 · 6.08, p. 13 and 8.06, p. 17 · fictional Diploma case*

A warehouse changes the roller material and its alignment procedure on the same day. Failures decline. Both changes are plausible, and work volume also declined. Identify the event precisely, verify exposure and preserve the versions and observations linking each unit to each change. A before-and-after comparison alone leaves several explanations open.

Suppose approved test facilities provide equal exposure of 1,000 operating hours in each of four combinations under comparable load. With the old material, failures fall from eight to six under the revised procedure. With the new material, they fall from seven to two. The observed reduction associated with the procedure is two failures per thousand hours on the old material and five on the new. The difference between reductions is three. This suggests the effect may depend on the material.

Treat that contrast as a clue. Small counts can move noticeably through chance. Check repeated observations, exposure, unit assignment, shift differences and the proposed physical mechanism. When legitimate comparison is impossible, acknowledge uncertainty and use suitable evidence from existing cohorts. Do not remove required controls to create a comparison. Une interaction signifie que le résultat d’un changement peut dépendre de l’autre.

**Can management claim the new material alone prevented six failures per thousand hours?**

<details><summary>Check your reasoning</summary>

No. Eight to two compares both changes together. Holding the procedure fixed at its original version gives eight versus seven. Holding it at its revised version gives six versus two. Report both contrasts, verify the mechanism and monitor recurrence after any authorised decision.

</details>

#### Choose a maintenance task that can interrupt the failure mechanism

*Diploma · IAM Qualifications Syllabi v2.0, 6.08, p. 13 · original Diploma scenario*

A noncritical conveyor repeatedly stops after bearing wear. A detectable warning appears before loss of function. The interval from first detectability to functional failure is often called the P–F interval. A condition task is useful only if detection is reliable and enough time remains to act. A shorter inspection interval can add downtime and waste if the warning is poorly understood.

In a fictional deterministic model the shortest warning period is 18 operating days. Diagnosis, spare delivery and intervention together take seven operating days after detection. A warning appearing just after inspection could wait almost an entire inspection interval. With a 12-day interval, allow up to 12 + 7 = 19 days. The plan can miss the opportunity. An eight-day interval gives 18 − 8 − 7 = 3 days of margin in this model.

In practice, validate the warning under actual duty and check missed detections, changing utilisation and uncertainty in lead time. Compare an improved sensor, a shorter response route and redesign against repeat interventions, waste and production losses. Review recurrence per operating hour together with false alarms and maintenance disruption. La fréquence utile dépend aussi du temps nécessaire pour intervenir.

**A supplier change lengthens response to eleven operating days. Is the eight-day plan still supported by the model?**

<details><summary>Check your reasoning</summary>

Eight plus eleven equals nineteen, beyond the eighteen-day bound. For positive margin under these assumptions the interval must be less than seven days. Reassess the response route and the evidence behind the bound before issuing any revised task. This exercise cannot set a field inspection schedule.

</details>

**Failure judgement**

Seek comparable configurations that differ in one intervention or a planned factorial comparison where appropriate. Preserve exposure and reporting quality. A bundled rollout estimates the combined association only.

Deux changements simultanés brouillent l’attribution.

IAM Syllabi v2.0 pp. 13, topic 6.08

Preserve relevant evidence through authorized procedures and define the failed function and conditions. Establish a timeline from records and interviews; distinguish failure mode, direct cause, contributing factors and systemic causes. Develop competing hypotheses and seek evidence that would disconfirm each. Select controls targeted at the verified mechanism, with owners and completion criteria. Monitor recurrence and unintended effects across similar assets. Where immediate evidence is insufficient, make proportionate containment decisions and escalate uncertainty. Do not blame an operator before investigating workload, instructions, competence and equipment design.

**Example** · A batch of assets fails after a process change. Compare dates, configurations, material lots, work instructions and other changes. A temporal association is a hypothesis, not proof.

**Exam trap** · A repeated repair restores service but may leave the root cause intact.

**Three failures follow a software update. What would justify attributing them to the update?**

<details><summary>Compare your answer</summary>

Preserve versions, event times and exposure. Compare affected and unaffected configurations, including those updated without failure. Look for an alternative change such as increased load. Reproduce the mechanism under controlled test conditions and check recurrence after correction. Containment can precede causal certainty.

</details>

#### Fewer failures, worse performance

After retraining, failures fell from 12 to 8. Operating hours fell from 6,000 to 2,000. Compare observed rates and design a check on effectiveness.

<details><summary>Reasoning and changed assumptions</summary>

Before = 12/6,000 × 1,000 = 2 failures per thousand hours. After = 8/2,000 × 1,000 = 4. The rate doubled despite fewer events. Check event definitions, changing duties, unit mix and uncertainty with small counts. Trace the failure mechanism and observe the revised task. Do not infer the training caused deterioration.

If a new alarm now detects minor events previously missed, reconstruct comparable severity classes. Preserve raw events and register any change in definition. Une hausse de détection peut ressembler à une baisse de fiabilité.

[IAM syllabus v2.0 · M6 · p. 13](https://theiam.org/media/1387/iam-qualifications-syllabi-ver-20.pdf#page=13)

</details>

### 6.09 · Judgement: information migration and assurance (M6-D09)

#### Rebuild the decision that a data migration silently changed

*Diploma · IAM Qualifications Syllabi v2.0, 6.09, p. 13 · original Diploma scenario*

A legacy planner calculates a due date from the last qualifying inspection. A replacement system appears to use the latest closed work order. A repair closed after the inspection can postpone a task without changing the imported inspection date or the total number of jobs. Decide which business rule is authorised before reconciling records.

In a controlled example the qualifying event is on operating day 20 and the interval is 90 operating days. An unrelated repair closes on day 48. The approved due day is 20 + 90 = 110. A faulty mapping produces 48 + 90 = 138, moving the deadline by 28 operating days. On day 115, the original task is overdue by five days and the new report shows 23 days remaining.

Reproduce examples for each relevant class including missing evidence, an approved reset and a late correction. Compare the next due day and whether an order is actually raised. Ask the rule owner to confirm the expected result, retain input snapshots and trace the version used. Review all records affected by the rule and preserve a workable prior schedule until acceptance. Une date correctement copiée peut alimenter une mauvaise règle.

**An analyst suggests subtracting 28 days from every new date. What would this break?**

<details><summary>Check your reasoning</summary>

The gap depends on each repair history. Units without an intervening repair would be shifted early, and genuine reset events could be mishandled. Correct the event selection, regenerate schedules, reconcile differences and confirm outstanding jobs before release.

</details>

**Migration judgement**

Join old and new work orders on persistent identifiers. Compare linked asset, status and due date. Review authorised remappings and reject unresolved critical links before treating the migration as accepted.

Contrôle les liens entre objets, pas seulement les totaux.

IAM Syllabi v2.0 pp. 13, topic 6.09

Define authoritative identifiers and field-level ownership before transferring records. Profile nulls, invalid codes, duplicates and orphaned relationships. Map source-to-target values and record conversion rules, transformations and rejected rows. Dry-run imports; reconcile counts by status and class, not only total count. Sample critical assets against physical evidence, verify linked maintenance and document acceptance criteria. Use authorized cutover, backup and rollback, and monitor exceptions after release. Preserve record lineage and avoid overwriting source history without governance.

**Example** · An import contains 1,000 records, matching the source count, but 30 child assets reference nonexistent parents. Count reconciliation alone is insufficient. Correct relationships or quarantine exceptions before relying on the hierarchy.

**Exam trap** · A successful import message is not proof of correct data.

**A migration reconciles 10,000 rows on both sides. One hundred assets changed parent. Set acceptance criteria.**

<details><summary>Compare your answer</summary>

Reconcile identifiers, parent-child edges, effective dates, open jobs, next due dates and units. Review every critical exception against authorised changes. Prove a representative transaction survives a round trip, including history. Define rollback ownership and stop conditions before cutover. Equal counts allow both omissions and duplicates.

</details>

#### Migration exceptions without double counting

Among 500 assets, 24 lack verified dates, 16 have unresolved parent links and 7 have both issues. How many assets require investigation? Design a release gate.

<details><summary>Reasoning and changed assumptions</summary>

Add each list then remove the overlap once. 24 + 16 − 7 = 33 unique assets, or 33/500 = 6.6%. Quarantine affected decisions, reconcile to signed records, check hierarchy and regenerate due lists in a test area. The other 467 clear these two flags only. Sample for silent errors and obtain owner approval before switching over.

A clean-looking parent carries an incorrect inherited maintenance rule. Trace all descendants and reconsider which services can be released independently. En français, l’absence d’exception détectée ne prouve pas l’exactitude.

[IAM syllabus v2.0 · M6 · p. 13](https://theiam.org/media/1387/iam-qualifications-syllabi-ver-20.pdf#page=13)

</details>

### 6.10 · Judgement: supplier failure and recovery (M6-D10)

#### Negotiate an exit that restores productive capacity

*Diploma · IAM Qualifications Syllabi v2.0, 6.10, p. 13 · original Diploma scenario*

A contractor stops accepting repairs. The incoming provider is qualified for the job and promises short turnaround, but its capacity is limited. Distinguish the elapsed time for one job from the number of accepted repairs returned per week. Fast individual service can coexist with a growing queue.

Start with 30 jobs waiting. Twelve new jobs arrive each week and the replacement supplier returns ten accepted repairs weekly. Ignoring transfers and cancellations, closing queue = opening queue + arrivals − accepted returns. After four weeks, 30 + 4 × (12 − 10) = 38. Paying for priority on one item could simply move another down the queue.

Set an exit agreement covering rights to records, work in progress, parts, tooling, acceptance and responsibility for rejected returns. Test a representative job with the incoming supplier. Confirm any secondary resource is genuinely additional and track serviceable pool, age of the oldest critical job and quality on return. Un délai annoncé par appareil ne donne pas le débit du prestataire.

**A second provider adds five accepted repairs weekly from the start of week five. How long to clear the accumulated queue?**

<details><summary>Check your reasoning</summary>

Combined throughput is 10 + 5 = 15. Net clearance is 15 − 12 = 3 per week. Clearing 38 needs 38 ÷ 3 = 12.67 weeks, so the queue clears during the thirteenth additional week under uniform flow. Test shared parts constraints and immediate continuity independently of this average recovery forecast.

</details>

**Supplier judgement**

Confirm rights, file formats, configuration, tooling and the ability to execute a representative job. An exit clause establishes an entitlement. A timed rehearsal reveals whether the service can actually be recovered.

Teste la reprise avec un autre prestataire.

IAM Syllabi v2.0 pp. 13, topic 6.10

Assess the contract, actual nonconformity, service consequence and immediate containment needs. Distinguish contractual remedies from operational continuity: a penalty does not restore service. Determine affected assets, verify alternate capacity, communicate to owners and initiate corrective action with evidence. Evaluate the supplier's systemic causes, proposed recovery and effectiveness criteria. Escalate through contract governance, consider qualified alternative sources, and secure documentation and spares if exit is needed. Retain the owner's ability to decide on safe acceptance.

**Example** · A sole supplier misses turnaround by two weeks and records are incomplete. Activate verified contingency, identify affected assets, request recovery and traceability evidence, then assess contractual remedies.

**Exam trap** · Never assume a nominal second supplier is qualified or has available capacity.

**A service provider fails financially. What must be recovered besides the equipment?**

<details><summary>Compare your answer</summary>

Map rights to technical data, configuration, tooling, software, stock, warranties and subcontractors. Confirm lawful access and competence of the fallback provider. Prioritise minimum service and track temporary approvals. Exercise the transition with an actual data import and timed sample job.

</details>

#### When to activate a fallback

A store has 48 serviceable kits and consumes six per week at a fixed rate. Twelve must remain in reserve. The incumbent will deliver at week 8. A qualified alternative needs four weeks after activation. When must you act?

<details><summary>Reasoning and changed assumptions</summary>

Usable buffer = 48 − 12 = 36 kits. Coverage = 36/6 = 6 weeks. The incumbent is two weeks late relative to the reserve boundary. Latest activation = 6 − 4 = week 2 if replacement stock becomes usable immediately. Confirm quantity, transport, qualification and actual receipt. Monitor weekly and trigger earlier if demand is uncertain.

Two weeks of incoming checks now follow delivery. Start at week zero. If any slippage occurs, escalate to the service owner for other qualified cover. Le délai pertinent se termine à la disponibilité réelle en magasin.

[IAM syllabus v2.0 · M6 · p. 13](https://theiam.org/media/1387/iam-qualifications-syllabi-ver-20.pdf#page=13)

</details>

### Integrated professional judgement

**A simulated asset portfolio faces overdue maintenance, inconsistent asset IDs, a supplier delay and a proposed new EAM interface. Budget permits only two major interventions this quarter. Write a decision note with immediate containment, prioritization, options, governance, phased implementation, evidence and KPIs.**

<details><summary>Compare your answer</summary>

Contain risk first: identify affected critical assets, verify status, restrict unsafe reliance and escalate through approved channels. Prioritize mandatory and service-critical backlog using agreed criteria. Determine whether data remediation is a dependency of the interface; sequence work accordingly. Confirm alternate supply and assess the interface benefit against risks and constraints. Sponsor approves funded priorities; accountable owners implement, test, reconcile and review. Track critical overdue tasks, service readiness, data exceptions and supplier performance. Multiple answers can be defensible if assumptions and trade-offs are explicit.

</details>

## M7 · Asset Management Information and Knowledge

### 7.01 · Information strategy and data governance (M7-L01)

#### Design information around a decision deadline

Data are recorded observations. Information is data placed in context for a decision. Knowledge includes the ability to interpret the evidence and act under uncertainty. An information strategy starts with decisions and the consequences of being wrong, then defines priorities for systems, standards, competence and investment.

For each decision specify the user, required fields, unit, meaning, time tolerance, validation rule and authoritative source. Assign an accountable owner, a steward handling quality and a custodian operating storage and access. Control the lifecycle from capture through verification, use, update, retention and authorised disposal. Reconcile system records to physical assets in both directions.

For a fleet release, a status must identify the exact unit, effective time, responsible authority and any restrictions. Measure unknown status among units proposed for release separately from overall completeness. Compare the cost of improving records with the decisions improved, while protecting mandatory evidence. ISO/TC 251’s 2024 overview §§7.6–7.7 distinguishes data and information from knowledge.

*IAM Syllabi v2.0 · 7.01 · p. 14*

**The database is 99% complete but the missing 1% contains all reserve units. Is release supported?**

<details><summary>Check your reasoning</summary>

Report critical completeness by decision population. Reconstruct reserve evidence before relying on the register and use an authorised fallback. A portfolio average hides concentrated exposure.

</details>

Identify which business decisions require information, at what granularity, quality, frequency and cost. Define data owners accountable for decisions, stewards maintaining standards, custodians operating systems and authorized users. Establish governance for access, classification, quality, retention, change, integration and improvement. Assess gaps and prioritize according to risk and value.

**Example** · Critical equipment records need traceable unique identity, condition, service status and verified inspection history more urgently than decorative metadata.

**Exam trap** · Collecting every possible field creates cost and may reduce quality. Start from decisions.

### 7.02 · Asset information standards and hierarchy (M7-L02)

#### Reconstruct the configuration at a disputed date

*GFMAM Landscape v3.0, §5.5, pp. 68–69*

A configuration item is an element whose identity and state must be controlled for a particular purpose. A technical baseline is an agreed snapshot including relationships, applicable documents and versions. Configuration status accounting records which changes are proposed, approved, installed, verified or outstanding. A baseline can remain authoritative even when the installation has drifted.

Suppose a component change is approved on Monday, installed Wednesday and entered in a fictional HxGN EAM system on Friday. A Thursday event must be investigated against the installed configuration. Preserve effective time and entry time separately. Identify the old and new serials, approvals, affected interfaces and evidence of verification. Do not equate approval with installation or installation with release.

Reconcile approved, installed and recorded states using independently selected evidence. A variance needs a decision, an owner, its permitted duration and disposition. After resolution update linked job plans, spares and training where affected. Retain superseded versions for traceability.

**Which configuration should a retrospective report show for Tuesday and Thursday?**

<details><summary>Check your reasoning</summary>

Tuesday should reflect the earlier installation. Thursday should reflect the Wednesday installation with the actual verification and release state. A report of what staff could see on Thursday may differ. Preserve both histories and flag any unsafe reliance on stale records.

</details>

#### Control the physical and recorded configuration together

An identifier tells you which item. A class groups items with similar characteristics. A functional location describes where a function is required. A parent-child relationship describes assembly at a point in time. Serialised components may change parent without changing identity.

When a component moves, close the previous relationship with an effective time, establish the new one and preserve history. Check configuration compatibility, transferred work, measurement units and due dates. Compare the approved baseline, actual installation and recorded state. Record deviations and who accepted them.

*IAM Syllabi v2.0 · 7.02 · p. 14 · Anatomy §§7.8.3, 7.8.6*

**Why not overwrite the old parent ID only?**

<details><summary>Check your reasoning</summary>

Historical events would be attributed to the wrong assembly. A time-bounded relationship supports recall, failure investigation and maintenance planning.

</details>

Define controlled terminology, asset classes, attributes, units, unique identifiers, parent-child relationships, functional locations, status values, condition grades, failure codes and service-life assumptions. Distinguish physical asset identity from its installed location and from a stock item. A hierarchy supports roll-up and relationships; prevent circular or duplicate identities. Use validation rules appropriate to each class.

**Example** · A replaceable serialized regulator retains its own history when moved to another apparatus, while its parent relationship changes.

**Exam trap** · Embedding mutable location or condition in a permanent identifier can make identity unstable.

### 7.03 · EAM, CMMS, ERP and integration (M7-L03)

#### Select an EAM architecture by following a transaction

A single suite can simplify identity and reporting while constraining specialist workflows. Integrated specialist systems preserve local capability while adding interfaces. Compare lifecycle support, data portability, roles, training, recovery, upgrade effort and supplier dependence. Demonstrate realistic tasks with exceptions before selecting a product.

In a fictional HxGN EAM deployment, the EAM record owns equipment configuration, the warehouse owns stock movements and finance owns payment. Agree shared identifiers, units, event time, permitted transitions and reconciliation rules. A nightly batch may suit monthly cost reports. A withdrawal affecting current dispatch requires a route that meets the shorter decision deadline.

Trace an order from request to reservation, issue, completion, financial posting and next maintenance date. Test delayed, duplicated and reversed events and changes made while offline. Compare ID sets and financial totals, then inspect meaning and linked records. Define what stops the cutover, who decides and how to reconcile transactions entered during rollback.

*IAM Syllabi v2.0 · 7.03 · p. 15*

**A successful interface message arrives after a work order was cancelled. What does technical success prove?**

<details><summary>Check your reasoning</summary>

It confirms transport under the test conditions. Validate the business state and sequence, route the late message for reconciliation and check for stock or payment effects before accepting the outcome.

</details>

CMMS emphasizes maintenance execution; EAM commonly covers broader lifecycle processes; ERP supports enterprise resources, finance and purchasing. Actual product scope varies. Define functional and nonfunctional requirements, process boundaries and authoritative sources. Interfaces use controlled keys, mappings, validation, error queues, reconciliation and security. Evaluate usability, availability, interoperability, support, migration and total cost.

**Example** · Purchase orders may originate in ERP, while work orders originate in EAM; approved interfaces reconcile parts usage and costs.

**Exam trap** · An integration does not make inconsistent master data correct. Do not query or change production without authorization.

### 7.04 · Data quality, acquisition and reporting (M7-L04)

#### Turn a specialist’s judgement into shared competence

*GFMAM Landscape v3.0, §4.6, pp. 58–59*

Tacit knowledge includes patterns recognised through experience. Explicit knowledge can be recorded and checked. Socialisation passes judgement through shared observation. Externalisation makes the cues and reasoning explainable. Combination assembles those explanations with existing information. Internalisation develops the ability to use the result in new situations.

A planner spots that orders closed at midnight are often automatic postings. A colleague shadows the planner. Together they describe how to recognise the posting route and exceptions. They combine the decision rule with workflow documentation and dated examples, then ask another shift to classify unfamiliar orders and defend its decisions.

Treat the rule as provisional until checked against source records. Assign ownership and a review trigger when software or practice changes. Compare disagreement cases to expose where context was lost. Guard against turning a local shortcut into an organisation-wide rule.

**Which evidence matters after the expert leaves?**

<details><summary>Check your reasoning</summary>

A successor can classify genuinely new cases, identify when the rule is unreliable and escalate appropriately. Successful file retrieval alone would test access.

</details>

#### Protect operational knowledge when experienced staff leave

A file contains explicit knowledge. Judgement often includes tacit cues such as recognising an unusual pattern in an inspection history. Identify decisions that depend on one person and estimate the consequence and time needed to replace that capability.

Observe the decision, capture normal and exceptional cases, compare interpretations and record the evidence and limits of each rule. Have a successor explain and apply the rule on an unfamiliar case under supervision. Maintain document ownership, validity and access after transfer.

*IAM Syllabi v2.0 · 7.04 · p. 15 · Anatomy §§7.8.2, 7.8.4*

**A team copied every manual to a shared drive. Has knowledge transfer succeeded?**

<details><summary>Check your reasoning</summary>

Test retrieval of the applicable revision and correct application to a new case. Access is necessary but does not demonstrate interpretation or competence.

</details>

Quality dimensions include accuracy, completeness, validity, consistency, uniqueness and timeliness. Define metrics with denominators and acceptance thresholds. Collect information at source, validate against rules and evidence, reconcile conflicts and correct root causes. Report anomalies and uncertainty; retain audit trail, data lineage and appropriate access. Handover data includes specifications, maintenance requirements, test evidence and acceptance.

**Example** · Of 200 active assets, 180 have verified required fields: completeness is 90% under that definition; this does not prove accuracy.

**Exam trap** · A dashboard is only as reliable as its data and calculation rules.

### 7.04 · Knowledge management and security (M7-L05)

Data are recorded facts; information organizes data for meaning; knowledge combines information with understanding and experience for decisions. Capture tacit expertise through mentoring, standard work, lessons learned and controlled documentation. Define access based on least privilege, separation of duties and authorized change control. Test backups and recovery; verify retention and disposal requirements.

**Example** · A senior technician documents diagnostic reasoning and trains colleagues rather than leaving knowledge in a personal notebook.

**Exam trap** · A backup is not a substitute for version control or tested recovery; a role name does not authorize all system access.

### 7.01 · Information strategy, ownership and governance (M7-D01)

#### Fund information that changes a decision

*Diploma · IAM Qualifications Syllabi v2.0, 7.01, p. 14 · example of a data improvement programme*

A service must decide today whether an item can be dispatched and next year which fleet to replace. For dispatch, staff need identity, release status and current restrictions before issue. For replacement, planners need failure exposure, cost, condition and support forecasts over several years. One monthly update cannot serve both time scales. Define the decision owner, harm from an error and time available to detect it before specifying a field.

A policy might require a traceable, authorised source for release decisions. The strategy specifies how to achieve that commitment across sites. The business owner approves the definition, risk tolerance and funding route. A steward investigates anomalies, a system custodian controls availability and the team performing the service records evidence at source. Specify rejection and escalation when release evidence is incomplete. Put collection, validation, publication and correction responsibilities in the operating procedure.

Build a gap register comparing needs with actual records. Separate fields that are unavailable from those that are present but wrong or obsolete. Prioritise a pilot by service consequence, effort and number of decisions affected. Measure corrected decisions and the continuing cost of capture. Review the register after a new service, merger or change in obligations. La qualité nécessaire dépend du risque lié à la décision.

**Among 200 dispatch records, 198 have a status and 188 of those are verified correct. Which percentage should management use?**

<details><summary>Check your reasoning</summary>

Completeness is 198 ÷ 200 = 99%. Verified accuracy among populated statuses is 188 ÷ 198 ≈ 94.95%. Confirmed correct coverage across the full population is 188 ÷ 200 = 94%. Report the missing and incorrect groups separately. A high completeness rate cannot authorise an individual release.

</details>

**Information governance**

Assign accountability to a business role with authority over use, funding and exceptions. A steward maintains definitions and resolves issues. IT can host and protect the record without owning its business meaning.

Distingue propriétaire métier, gestionnaire et hébergeur.

IAM Syllabi v2.0 pp. 14–15, topic 7.01

Begin with decision use cases and specify what information is needed, by whom, at what quality, frequency and cost. Map information flows from design, procurement, commissioning, operations, maintenance and retirement. Assign a data owner who approves definitions and quality rules, a steward who maintains them and a custodian responsible for technical services. Document authoritative sources, access rights, retention and escalation. Establish a roadmap for gaps based on the risk and value of decisions affected. Measure quality and adoption; periodically reconsider whether costly data collection still serves a business need. ISO 55001:2024 treats data, information and knowledge as management-system concerns.

**Example** · For replacement planning, the owner requires condition grades updated annually, verified failure history and support status. For a daily check, current status and the correct asset ID matter more. Different decisions justify different information quality and cadence.

**Exam trap** · Data governance is a decision-rights and accountability framework, not simply IT administration.

**Management wants every possible sensor reading stored forever. Build an information business case.**

<details><summary>Compare your answer</summary>

Start with a decision that could change. If better information avoids 12,000 expected loss each year at 8,000 annual cost, the margin is 4,000 before setup. Include validation, retention, access, integration and obsolescence. If no decision can change, revisit the claimed benefit.

</details>

### 7.02 · Asset information standards, taxonomy and configuration (M7-D02)

#### Calibrate the people assigning condition grades

*Diploma · IAM Qualifications Syllabi v2.0 · 7.02, p. 14 · illustrative information control*

An asset plan sends severe surface defects to engineering review. Two teams assign the same numbered grades but disagree on the boundary for referral. Start with a set of independently reviewed reference cases representing normal, borderline and severe observations under comparable conditions. Record the evidence, required referral, reason and version of the classification rule.

Suppose there are 100 reference cases. Ninety require no referral and ten require referral. An assessor labels all 100 as needing no referral. Overall agreement is 90 ÷ 100 = 90%. Yet the share of required referrals identified is 0 ÷ 10 = 0%. The class balance makes a poor decision process look reliable. Report missed and unnecessary referrals separately.

Rework the boundary using reference examples and a route for uncertain cases. Retest on fresh records and investigate whether lighting, camera angle, handling time or training explains the disagreement. Compare classification performance with the consequences and workload allowed by the approved plan. Une note globale peut masquer toutes les erreurs critiques.

**After revision, the assessor identifies nine of the ten cases requiring referral and incorrectly refers four of the other ninety. Did performance improve despite the extra reviews?**

<details><summary>Check your reasoning</summary>

Correctly classified cases now total 9 + (90 − 4) = 95. Agreement is 95%. Nine out of ten required referrals are detected. One is still missed and four additional reviews were unnecessary. Evaluate the remaining miss against service risk and confirm performance on new cases before accepting the revised method.

</details>

#### Calibrate condition grades against the function required

*Diploma · IAM Qualifications Syllabi v2.0, 7.02, p. 14 · illustrative information standard*

For a packaging line, the agreed function is to process at least 90 compliant cartons per minute under a defined load. A visible defect is an observed departure from the agreed condition standard. A functional failure occurs when the required duty is lost. A worn roller may still deliver 96 cartons per minute. A healthy roller can sit on a line delivering only 80 because a different part has failed. Record the observation and the function separately.

Develop a class dictionary with the physical identifier, location, units, operating conditions, method, assessment date, evidence, assessor and version of the standard. Define each grade by observable examples. Use reference images and borderline cases, ask two teams to grade independently, then resolve disagreement and retest. Keep unknown separate from good condition. Specify the service period required, support horizon and method for reassessing remaining life under changed loading.

For performance use accepted output per running minute. For utilisation define running time divided by time available under the agreed calendar. Record exclusion rules. Check with operations that the measure supports the plan. A high utilisation target can consume reserve capacity needed for peak demand. Un taux d’utilisation ne prouve pas l’aptitude à remplir une fonction.

**A line runs for 300 of 400 available minutes and delivers 26,400 compliant cartons. Does it meet the running-rate requirement?**

<details><summary>Check your reasoning</summary>

Utilisation is 300 ÷ 400 = 75%. Running rate is 26,400 ÷ 300 = 88 compliant cartons per minute, two below the specified average under the stated conditions. Output per available minute is 66. That last measure includes downtime and answers a different question. Check measurement boundaries before diagnosing the cause.

</details>

**Condition standards**

Define each ordinal grade with observable evidence, examples and rules for missing information. Run independent ratings on common cases. Do not assume equal distances between categories when aggregating results.

Les classes ordinales ne sont pas forcément équidistantes.

IAM Syllabi v2.0 pp. 14–15, topic 7.02

Design an asset information standard by class and lifecycle stage. Define unique IDs, descriptions, units, controlled classifications, required attributes, relationships and validation rules. Separate serialized physical assets from functional positions and inventory catalogue items. Hierarchies should reflect a defined purpose; physical decomposition, location and functional systems may need separate relationships. Maintain configuration baselines and controlled changes when components are installed, moved or replaced. Apply consistent naming and failure coding, and distinguish missing, unknown and not applicable values. Test referential integrity and avoid duplicate or recycled identifiers. Document how information is handed over and updated.

**Example** · A regulator can move between breathing sets. Keep its serial identity as a component asset, record installation history and link to the current parent; do not rename it to match the parent each time.

**Exam trap** · An asset hierarchy cannot represent every relationship by one parent-child tree alone.

#### Configuration, information and knowledge in an EAM migration

In a fictional HxGN EAM design, a physical component, a functional position and a stock part are different objects. A position answers where a function is delivered. A serialised component carries history through moves. A part describes what can be ordered. The exact local implementation must be confirmed before mapping.

When a component changes parent, preserve the old relationship and its effective period. Reconcile the new relationship, the outstanding work and the source of the due date. Test one historical query and one future scheduling transaction. A present-day export may pass count checks while corrupting a past incident investigation.

A measurement is data. Interpreting it against duty, configuration and a threshold produces information for a decision. The experience that identifies a misleading reading is knowledge. Capture the reason for an exception, its limits and how it can be tested. Verify transfer by observing a second person handle a comparable exception.

**A moved component suddenly inherits the new parent’s commissioning date. What should the migration team investigate?**

<details><summary>Compare your answer</summary>

Reconcile the component’s own baseline, authorised maintenance rule, event history and relationship dates. Identify which objects were affected, preserve source evidence and validate the corrected schedule against known examples. Do not invent a universal inheritance rule.

</details>

ISO/TC 251 §§7.6–7.7 · IAM syllabus 7.01–7.04

**A serialised regulator moves between two assemblies. How should the history be preserved?**

<details><summary>Compare your answer</summary>

Keep a stable component identity and distinct functional positions. Close the old installation interval and open the new one with effective dates. Attach maintenance history to the relevant object and record the as-maintained configuration. Test for overlapping positions and query the parent at a past incident date.

</details>

### 7.03 · Selecting and integrating EAM systems (M7-D03)

#### Prove an integration works outside the demonstration

*Diploma · IAM Qualifications Syllabi v2.0, 7.03, p. 15 · fictional HxGN EAM and ERP implementation*

Follow one item from job planning to a stock issue and financial posting. List the decisions at each step and identify which application owns each value. Ask the two suppliers to demonstrate the same normal transaction and the same exceptions with representative users. Score integration reliability, recovery effort, accessibility and lifecycle cost against pre-agreed criteria. A feature list cannot show whether a user can resolve an ambiguous result during a shift.

Suppose the ERP records the stock issue but the EAM client never receives confirmation. A retry should carry the same unique business transaction key. The receiving system recognises the completed event and returns its result without issuing stock again. A genuinely new issue needs a new key even when item, quantity and time appear identical. Reconcile source and destination and assign unresolved exceptions to an owner. Un doublon technique et deux sorties légitimes peuvent avoir le même contenu.

Before rollout, trial real workloads across shifts. Observe scanners, gloves, network delays, language and workarounds. Check applicable retention and access obligations, workforce effects, device disposal costs and supplier price changes. Rehearse migration and rollback, reconcile balances and obtain process-owner acceptance. After launch trend duplicate postings, incomplete links, correction time and support cost per accepted transaction. Review any shift in error patterns.

**A buyer proposes blocking every repeated issue of the same item to the same job for one minute. Which two tests challenge this shortcut?**

<details><summary>Check your reasoning</summary>

First record two legitimate issues of the same quantity within one minute. Both must post. Then retry a single confirmed transaction after several minutes due to lost acknowledgement. It must remain a single issue. Compare stock, work-order consumption and finance entries in both applications.

</details>

**System integration**

Give each business event a stable key. The receiver records the committed result and recognises a replay. Test loss of acknowledgement as well as duplicate delivery. Two legitimate issues must have separate keys.

Un nouvel envoi du même événement ne doit pas doubler le mouvement.

IAM Syllabi v2.0 pp. 14–15, topic 7.03

Start with business processes and fit-gap analysis before choosing technology. Identify functional requirements for assets, work, planning, inventory and reporting, plus nonfunctional needs for security, availability, usability and performance. Establish a system-of-record matrix: ERP may own purchasing and financial accounts, EAM may own maintenance status, and a technical repository may own approved documents. Interfaces need keys, field mapping, validation, duplicate handling, error queues, retry and reconciliation. Evaluate configuration versus customization, lifecycle upgrade costs and vendor lock-in. Use representative acceptance tests, migration rehearsal, role testing and recovery validation. Define operational support and ownership after go-live.

**Example** · A purchase order originates in ERP and receipts update EAM inventory. Test duplicate messages, partial receipts and failed delivery as well as normal success; reconcile quantities and exceptions.

**Exam trap** · An API connection is not a complete integration unless semantic mapping, error handling and reconciliation are managed.

**An interface sends a completed job twice. Stock is issued twice. Design a control.**

<details><summary>Compare your answer</summary>

Separate the authoritative job from the stock ledger. Send a unique transaction key and make retries idempotent, meaning the same event cannot create a second issue. Reconcile quantities, quarantine exceptions and distinguish a legitimate second issue from a repeated message. Test failure after posting but before acknowledgement.

</details>

### 7.04 · Quality, acquisition, reporting and knowledge retention (M7-D04)

#### Reconstruct a trend before reporting a deterioration

*Diploma · IAM Qualifications Syllabi v2.0, 7.04, p. 15 · reporting and handover*

A site changes its failure code so that warning alarms now count as breakdowns. The monthly total rises from 20 to 36 while exposure increases from 10,000 to 12,000 operating hours. Preserve source events and coding versions. Review work orders against an agreed definition and flag missing exposure or inconsistent event dates. Correct records with an attributable change history rather than silently replacing the original observations.

Twelve of the 36 events were alarms without loss of function. Under a consistent breakdown definition, the new total is 36 − 12 = 24. Rates per thousand hours are 20 ÷ 10,000 × 1,000 = 2 and 24 ÷ 12,000 × 1,000 = 2. Report both the coding break and the adjusted rates. Equal observed rates do not establish equal underlying failure risks. Compare operating duty, uncertainty and repeat events before drawing that conclusion.

Release a dated report with population, exclusions, source, owner and recipients. Store approved versions and evidence under controlled access. At handover provide asset identities, installed configuration, test and acceptance evidence, open limitations, maintenance triggers, technical references and named support. Ask the operating team to retrieve the record, identify the next task and explain how a later change will reach every affected user. La transmission réussit quand le destinataire peut agir avec les données reçues.

**Only eight of the twelve suspected alarms have supporting records. How should the report change?**

<details><summary>Check your reasoning</summary>

Four remain uncertain. With eight confirmed exclusions the maximum is 36 − 8 = 28 breakdowns, or about 2.33 per thousand hours. The minimum remains 24, or 2 per thousand. Show this range and assign investigation of the four cases. It represents classification uncertainty, not a statistical confidence interval.

</details>

**Information delivery**

Trace records from observation through code mapping, extract and aggregation. Compare a sample under both rule sets and mark discontinuities in the trend. Reconcile exceptions with those who recorded them.

Une nouvelle définition peut créer une rupture de série.

IAM Syllabi v2.0 pp. 14–15, topic 7.04

Define data quality dimensions and measure them separately: completeness, accuracy, validity, consistency, uniqueness and timeliness. Establish sampling or automated tests and thresholds proportionate to decision risk. Acquire data at source using controlled procedures; verify commissioning handover and change updates. Document lineage and reconcile conflicts against authoritative evidence. Reporting should specify population, period, numerator, denominator and exclusions, and explain uncertainty. Knowledge management captures tacit judgement through mentoring, structured failure reviews, work instructions and controlled lessons learned. Protect information with least privilege, backups, retention and tested recovery; ensure people can access required knowledge during disruption.

**Example** · Of 250 critical records, 240 have a populated inspection date, but a sample finds three dates inconsistent with approved reports. Completeness is 96%; accuracy requires a distinct verification sample and confidence assessment.

**Exam trap** · A complete field is not necessarily accurate, and a correct snapshot may become stale.

**A register contains 980 populated fields out of 1,000. A random check of 100 populated fields finds 12 errors. Report quality.**

<details><summary>Compare your answer</summary>

Completeness is 98%. Estimated accuracy conditional on population is 88%. Under representative sampling, estimated populated-and-correct proportion is 0.98 × 0.88 = 86.24%. It is an estimate, with sampling uncertainty. Stratify critical records and capture expert rules before retiring legacy staff knowledge.

</details>

### Data model and migration

**Design a small EAM database for a fictitious fleet with serialized parent and child assets, functional locations, work orders and inventory parts. Explain keys, ownership, quality checks, handover and how to find overdue open work orders.**

<details><summary>Compare your answer</summary>

Use assets(asset_id PK, parent_id FK, location_id FK, class, status), locations(location_id PK), work_orders(wo_id PK, asset_id FK, due_date, status, completed_date), parts(part_id PK), and issue transactions referencing parts and work orders. Retain child identity when moved. Data owners define mandatory fields and allowed status; validate uniqueness, relationships, dates, duplicates and authoritative sources. Reconcile imports and verify critical exceptions before acceptance. In a sandbox: SELECT wo_id, asset_id FROM work_orders WHERE due_date < CURRENT_DATE AND status = 'OPEN'; adapt status and database dialect to the actual authorized system. Never test against unauthorized production data.

</details>

## M8 · Sustainable Asset Care and Performance

### 8.01 · Sustainability and circularity (M8-L01)

#### Translate sustainability into comparable service options

A sustainable service must remain viable over the decision horizon. Consider environmental burdens, workforce and community effects, affordability, resilience and future obligations. Start with a functional unit such as one year of specified fleet coverage. Equal numbers of purchased units may deliver different amounts of service.

Set boundaries for extraction, manufacture, logistics, operation, repair, replacement and recovery. Separate measured quantities from estimated factors and specify where costs or burdens occur. Apply binding limits first, compare remaining trade-offs and disclose impacts that cannot credibly be monetised. Avoid adding the same consequence to a score and to costs without accounting for the overlap.

Keeping a repairable machine emits an assumed 6 tonnes CO₂e per year. Replacement adds 15 tonnes initially and emits 3 per year with equivalent service. Annual saving = 3. Cumulative equality occurs after 15/3 = 5 years. At four years keeping emits 24 versus 27. At eight years it emits 48 versus 39. This comparison excludes other lifecycle changes and uses constant factors.

*IAM Syllabi v2.0 · 8.01 · p. 16*

**Why might an eight-year replacement recommendation reverse?**

<details><summary>Check your reasoning</summary>

A cleaner electricity supply could reduce the annual difference below 15/8 tonnes, or support might end earlier. Recalculate both paths under the same scenarios and check materials, workforce and service risks separately.

</details>

Asset decisions have economic, environmental and social effects across their lifecycle. Consider material use, energy, emissions, waste, repairability, worker safety, service accessibility and resilience. Avoid shifting impacts between lifecycle stages or organizations. Assess options using appropriate system boundaries and evidence; comply with legal requirements and integrate sustainability objectives with the asset strategy.

**Example** · A longer-lived repairable asset may reduce material demand, but high energy consumption can offset benefits; compare both over a consistent service horizon.

**Exam trap** · Circularity is not always achieved by keeping an asset forever.

### 8.02 · Maintenance effectiveness and inventory (M8-L02)

#### Connect reliability, maintainability and availability

Reliability asks whether a required function continues throughout an interval under defined conditions. Maintainability concerns restoring it within a specified time under stated conditions. Availability concerns whether the function is ready when needed. A system can fail frequently yet show high availability when restoration is very fast.

A repairable asset operates 980 hours and spends 20 hours down across four failures. Mean operating time between failures is 980/4 = 245 hours. Mean downtime is 20/4 = 5 hours. Observed availability for that boundary is 980/(980+20) = 98%. If twelve downtime hours are spent waiting, hands-on repair averages only (20−12)/4 = 2 hours. Specify whether logistics are included.

*IAM Syllabi v2.0 · 8.02 · p. 16 · Anatomy §7.7.3*

**Which intervention changes availability without changing the failure rate?**

<details><summary>Check your reasoning</summary>

Reduce waiting for parts or authorisation while preserving the required controls. Measure downtime per failure separately from the number of failures per operating hour.

</details>

Maintenance effectiveness is whether work prevents or manages functional failure and supports required performance. Choose tasks from failure behaviour, criticality and evidence, review frequency and use competent personnel. Condition monitoring may use vibration, thermal, oil or other indicators appropriate to the mechanism. Spare policy balances holding cost, lead time, demand, obsolescence and downtime risk.

**Example** · A critical spare with a long lead time may justify stock despite low average demand.

**Exam trap** · Do not infer that more stock or more maintenance automatically improves outcomes.

### 8.02 · Reliability, availability and maintainability (M8-L03)

Reliability is ability to perform a required function under stated conditions for a specified period. Maintainability concerns restoration under stated conditions. For a repairable system with simplified steady-state assumptions, inherent availability = MTBF/(MTBF+MTTR). Operational availability includes broader downtime such as logistics and administrative delays. Define exposure and boundaries; distinguish failure rate from probability.

**Example** · A unit has MTBF 100 hours and MTTR 5 hours, giving simplified inherent availability 100/105 = 95.24%.

**Exam trap** · Do not use the formula blindly for a fleet with correlated failures or nonstationary data.

### 8.03 · Capacity, utilization and rationalization (M8-L04)

#### Understand the difference between average load and peak capability

Capacity is the service achievable in a defined period under stated constraints. Utilisation relates actual output or usage to an explicitly chosen capacity. Demand may include requests never fulfilled. Recorded throughput can therefore underestimate the service required.

A test station can process eight routine orders per hour, but arrivals peak at twelve for two hours. Starting empty, the backlog grows by four per hour to eight. If arrivals then fall to six per hour, spare capacity is two per hour and clearance takes four hours. Daily average utilisation alone hides the wait.

*IAM Syllabi v2.0 · 8.03 · p. 16–17 · Anatomy §7.5.1*

**Could an additional booking system solve this without new equipment?**

<details><summary>Check your reasoning</summary>

Only if enough demand can move across time while meeting service requirements. Check urgent arrivals, staffing, variability and the queue after rescheduling.

</details>

Evaluate service demand, effective capacity, utilization, reliability and redundancy. Low utilization can reflect excess capacity or intentional reserve. Assess system dependencies and failure scenarios before consolidation. Compare alternatives including sharing, reconfiguration, demand management and retirement; plan and verify benefits.

**Example** · One backup test facility appears underused but prevents prolonged service interruption during primary facility failure.

**Exam trap** · Utilization is not the same as availability or value.

### 8.04 · Life extension, renewal and retirement (M8-L05)

#### Manage retirement as a service transition

Retirement ends an asset’s assigned function. Decommissioning makes withdrawal controlled, and disposal determines its next destination. These milestones can occur on different dates. A sale agreement does not necessarily extinguish record, environmental or restoration obligations.

Check demand and alternatives, approve the new service arrangement and assign owners for each residual duty. Inventory dependencies, software licences, stored records, rented parts, materials and shared services. Require appropriate specialist controls for hazards. Decide which items may be reused, returned, recovered or disposed of and what evidence closes each route.

A retired pump still supplies a monitoring signal to the building system. Before withdrawal, test the replacement path and emergency arrangements. Capture final readings and configuration. Change the status in EAM, stop future work only when obligations allow, reconcile accounts and retain handover evidence. Verify site restoration and any continuing monitoring after transfer.

*IAM Syllabi v2.0 · 8.04 · p. 17*

**A contractor provides a collection receipt. Is the retirement complete?**

<details><summary>Check your reasoning</summary>

Collection proves custody changed. Check the agreed final treatment evidence, service continuity, linked records, residual liabilities and authorised closeout before declaring completion.

</details>

Review condition, remaining useful service, failure risk, obsolescence, maintainability, compliance and future demand. Compare refurbishment, renewal, replacement and retirement. Plan safe withdrawal, hazardous material management, records, recycling and disposal; confirm actual outcomes. Extend life only within approved technical and regulatory limits.

**Example** · An obsolete safety device might remain in good condition but lack approved support; replacement may be justified by lifecycle risk.

**Exam trap** · A useful-life estimate is not permission to exceed a mandatory retirement limit.

### 8.05 · Performance measurement and control (M8-L06)

#### Build a performance review around decisions

Choose measures at three levels. Asset condition describes the physical resource. Process measures show how interventions are delivered. Service indicators describe the outcome. Define owner, denominator, timing, data quality and the decision triggered by a deviation.

Preventive completion increases while emergency availability falls. Compare critical and noncritical work, the duration of planned outages, failures shortly after intervention and spare stock. Benchmark against a similar duty cycle and operating environment. Pair a leading indicator with an outcome and a guardrail against gaming.

*IAM Syllabi v2.0 · 8.05 · p. 17 · Anatomy §7.10.1*

**Why could 100% scheduled completion hide deterioration?**

<details><summary>Check your reasoning</summary>

The schedule may exclude overdue work awaiting parts. Reconcile all obligations to the scheduled population and examine critical exceptions outside it.

</details>

Choose KPIs linked to objectives, define numerator, denominator, population, time window, target, owner and data source. Leading indicators track controls (e.g. critical PM compliance); lagging indicators track outcomes (e.g. service failures). Balance cost, quality, risk, availability and service. Analyze trends and investigate unusual changes before action.

**Example** · 95 of 100 due PM tasks completed on time gives 95% compliance, assuming those 100 form the defined denominator.

**Exam trap** · Changing the denominator to exclude overdue work can create false improvement.

### 8.06 · Failure analysis and learning (M8-L07)

#### Choose the depth of a failure review

An immediate repair restores function. A causal investigation explains the sequence and conditions. An improvement changes the future likelihood or consequence. Set investigation depth according to potential consequence, recurrence and learning value. A near miss can merit deeper analysis than a costly isolated repair.

Build an event timeline from independent records and preserve uncertainty about times. Distinguish the failed component from the reason it failed and the barriers that allowed service loss. Compare similar assets that did not fail. Record which evidence would change the conclusion and measure recurrence per comparable exposure.

*IAM Syllabi v2.0 · 8.06 · p. 17 · Anatomy §7.7.6*

**A damaged part is replaced and the order closed. What remains?**

<details><summary>Check your reasoning</summary>

Check the enabling conditions, effect on related assets and whether the corrective action addresses the mechanism. Schedule an effectiveness review after enough relevant use.

</details>

Use structured investigation such as 5 Whys, fishbone, fault tree or evidence-based root-cause analysis as appropriate. Separate symptoms, failure modes, direct causes, contributing factors and systemic causes. Analyze evidence and test competing explanations rather than jumping to blame. Implement actions at the appropriate level and verify recurrence and control effectiveness.

**Example** · Repeated seal failures may stem from incompatible materials, process variation or supplier change; compare evidence before selecting an action.

**Exam trap** · A 5 Whys chain is a hypothesis, not proof by itself.

### 8.07 · Quality assurance and improvement (M8-L08)

#### Make improvement visible after the audit closes

Quality assurance builds confidence in the process. Quality control examines outputs. Improvement changes the system that generates those outputs. The same defect can require immediate containment, a corrected item and a separate action to prevent recurrence.

For missing traceability, sample records back to physical equipment. Confirm whether the defect entered at registration or through a later interface. Test a revised control on normal and exception routes, document its owner and compare residual errors using the same definitions over time.

*IAM Syllabi v2.0 · 8.07 · p. 17 · Anatomy §7.10.2*

**A mandatory entry field eliminates blanks. Why can quality still fall?**

<details><summary>Check your reasoning</summary>

People may enter placeholders to continue work. Check validity against independent evidence and give users a controlled route for genuinely unknown data.

</details>

Quality assurance builds confidence that processes meet requirements; quality control checks outputs against acceptance criteria. Use process mapping, PDCA and DMAIC, measure baseline, analyze causes, improve and control. Pareto analysis can identify major categories; control charts distinguish common and special cause variation when properly designed. Establish standard work and evidence of effectiveness.

**Example** · A team measures inspection turnaround, identifies rework from incomplete data, pilots validation and monitors results.

**Exam trap** · Control limits are not the same as specification limits.

### 8.08 · People, competency and workload (M8-L09)

#### Build a competence matrix that survives staff turnover

*GFMAM Landscape v3.0, §4.4, pp. 54–55*

Begin with critical decisions from board approval through field execution. For each role specify what the person must know, what they must demonstrate, relevant experience, limits of authority and who may assess them. Distinguish training attendance, competence evidence and current authorisation.

In an illustrative matrix, classify staff as observing, supervised, independently competent or authorised to assess others. These local categories are not an IAM scale. Record the last evidence, next review, scope and restrictions. Compare the roster with simultaneous needs. Two authorised staff can still leave a gap if both cover the same shift.

Use observed work, an unfamiliar exception and a discussion of consequences. Check assessor consistency by reviewing borderline cases together. Provide protected practice time and test the contingency when the usual specialist is unavailable.

**An external certificate covers the technology but not the local release decision. What evidence is missing?**

<details><summary>Check your reasoning</summary>

Confirm practical application to the specific configuration, understanding of local constraints and a valid delegation. Do not infer formal decision rights from training alone.

</details>

#### Build a competence and resource forecast

Headcount, available hours and authorised competence are different constraints. Translate forecast activities into skill-specific effort and map credentials, expiry, supervision, absence and training. Identify shifts where only one person can authorise a critical task.

A plan needs 24 specialist hours per week. Two qualified people offer 16 hours each, with eight total hours reserved for other duties. Net capacity is 32−8 = 24. There is no buffer for absence. A trainee may reduce short-term capacity if supervision is needed. Compare cross-training, contracted support and rescheduling.

*IAM Syllabi v2.0 · 8.08 · p. 18 · Anatomy §§7.4.3, 7.5.7*

**Why is a training certificate insufficient as the only evidence?**

<details><summary>Check your reasoning</summary>

Check relevant knowledge, observed performance under the intended conditions, experience with exceptions and any required authorisation. Reassess after significant changes.

</details>

Estimate workload by task volume, duration, competence, shift capacity, travel and overhead; include emergency demand and absence. Build a competence matrix with required levels, verified assessment, authorization and renewal. Assign work to competent people, plan succession and monitor outcomes. Challenge unrealistic workload and justify resource changes with evidence.

**Example** · A preventive maintenance programme requires 600 skilled hours per year but only 480 are available; identify outsourcing, training, redesign or funding options.

**Exam trap** · Training attendance alone does not demonstrate competence to perform critical work.

### 8.09 · Compliance, ethics and assurance (M8-L10)

#### From an obligation to an auditable control

Distinguish binding duties, contract terms, adopted standards, internal rules and voluntary guidance. Determine jurisdiction, scope, applicability date and competent interpretation. A register is useful only if changes reach the equipment, people and suppliers they affect.

Build a trace from source to applicable population, control, owner, due date, evidence, escalation and review. For a revised inspection requirement, compare affected equipment classes to purchase records and physical locations. Test one path from requirement to result and another from an asset back to its authority. Include exceptions and expired evidence in the sample.

If a supervisor requests backdating, preserve the original event, document any correction with its actual date and use the appropriate escalation channel. Protect the service while the exposure is assessed. Separate immediate correction from causal investigation, action and subsequent effectiveness testing. Escalate uncertainty for qualified advice.

*IAM Syllabi v2.0 · 8.09 · p. 18*

**An audit sampled only completed orders and found no overdue work. What defect in scope remains?**

<details><summary>Check your reasoning</summary>

Assets without generated orders could never enter that sample. Independently establish the population and reconcile obligations to generated, completed and outstanding work.

</details>

Maintain a register of applicable obligations and translate them into controls, responsibilities and evidence. Monitor changes and verify compliance through inspections, audits and review. Address nonconformities and report according to applicable rules. Ethical decisions consider stakeholders, transparency and conflicts of interest. Specific legal obligations depend on jurisdiction, asset and use.

**Example** · An inspection requirement changes; update approved task plans and affected assets, train users and verify implementation.

**Exam trap** · An EAM due date is not itself the source of a legal obligation. Check the actual applicable requirement.

### 8.01 · Sustainable lifecycle management (M8-D01)

#### Can a returnable crate improve the whole service?

*Diploma · IAM Qualifications Syllabi v2.0 · 8.01 · p. 16*

An emergency depot wants fewer discarded packages while maintaining access to small remote stations. Translate that organisational aim into a purchasing principle covering waste and access. The strategy is a shared return route. The asset plan specifies who issues, cleans, tracks, repairs and finally recycles each crate. Bring operators, procurement, finance, environmental specialists and station users together before fixing criteria.

Compare one successful delivery of the same quantity and quality over a stated route. Suppose manufacturing and end-of-life treatment together account for 12 kg CO₂e per reusable crate. Each completed cycle adds 0.4 kg for cleaning and extra transport. A one-way pack incurs 1 kg per delivery on the same boundary. Common transport cancels only if loading and distance really are unchanged. After n positive cycles the reusable intensity is 12/n + 0.4. For this to fall below 1, n must exceed 12/0.6 = 20. The first strictly better whole number is 21.

En français, le seuil dépend des rotations effectivement réalisées. A design life of 50 cycles does little good if crates disappear after ten. Pilot the return process, measure completed cycles, cash cost, water use, lifting burden, missed deliveries and absolute emissions. Revisit the sourcing decision where losses concentrate.

**A depot achieves 30 cycles per crate but expands from 1,000 to 1,500 deliveries. Did its packaging footprint fall?**

<details><summary>Check your reasoning</summary>

At 30 cycles, each delivery accounts for 12/30 + 0.4 = 0.8 kg. Total emissions rise from 1,000 × 1 = 1,000 to 1,500 × 0.8 = 1,200 kg. Against 1,500 one-way deliveries the depot avoids 300 kg. Give both comparisons and explain whether the strategy targets total emissions or intensity.

</details>

**Sustainable service**

Define the functional unit, service quality, boundary and number of successful reuses. Include social and operational consequences and also show absolute totals. Lower intensity can accompany higher total burden.

Compare le même service et les impacts totaux.

IAM Syllabi v2.0 pp. 16–18, topic 8.01

Define environmental, social, economic and service objectives over the entire lifecycle. Identify material extraction, manufacturing, transport, use-phase energy, maintenance, repair, renewal and end-of-life impacts. Compare alternatives using a common functional unit and system boundary; avoid transferring impacts between departments or stages. Consider resource efficiency, repairability, circular strategies, worker safety, resilience and accessibility. Quantify where evidence allows and document uncertainty. Integrate sustainability into specifications, supplier assessment, asset plans and investment criteria. Track actual outcomes and avoid claims based only on one attribute.

**Example** · Two appliances provide identical service. One uses less energy but has a short unsupported lifetime. Compare energy per service unit, replacement frequency, embodied impacts and disposal before deciding.

**Exam trap** · Recycling alone does not establish a circular or sustainable lifecycle strategy.

**Compare service footprints of 12 tonnes for 4,000 cycles and 15 tonnes for 6,000 cycles.**

<details><summary>Compare your answer</summary>

Convert to a common delivered service. A uses 3 kg per cycle, B uses 2.5. B has lower intensity but higher total impact at those volumes. Check whether extra cycles are needed, whether quality is comparable and whether an absolute carbon budget binds. Both intensity and total impact matter.

</details>

### 8.02 · Maintenance effectiveness, reliability and stores (M8-D02)

#### When maintenance depends on the last mile

*Diploma · IAM Qualifications Syllabi v2.0 · 8.02 · p. 16*

A repairable conveyor must clear outbound orders before dispatch. Compare its throughput and condition trend under equivalent load. For a bearing with a credible vibration precursor, establish how long the warning lasts. Where deterioration is abrupt or observations unreliable, a route of periodic readings may not manage the risk. Select an approved alternative such as redundancy or redesign according to consequences.

Suppose the shortest credible warning window is 12 days. In a conservative sequential scenario detection takes up to 4 days, confirmation 1, delivery to site 6 and restoration 2. That is 13 days, already too late. Reducing the supplier journey to 2 days gives 9 days, leaving 3 days for uncertainty. Check that the part can actually reach the correct shift. Reserve a compatible revision, specify replenishment and location, monitor shelf life and prove transfer from the store to the job.

Turn the decision into a work package with competent staff, downtime cover, scope, acceptance evidence and a return-to-service authority. Compare achieved throughput, new warning intervals and repeat repairs with the original assumptions. To recommend refurbishment, show that renewed capability and remaining support justify the interruption and cost. Reconsider regulatory constraints, noise affecting neighbours, discarded materials and energy prices before extending service.

**The store reports full stock, yet jobs await parts. Which measure should change?**

<details><summary>Check your reasoning</summary>

Trace the requested part and revision from reservation to receipt at the worksite. Measure complete, compatible kits delivered by the required time against kits due. Split shortages from picking delays, obsolete revisions and restricted access. Recalculate the intervention margin with observed delivery times before changing the inspection interval.

</details>

**Maintenance effectiveness**

Compare credible warning intervals with detection lag, diagnosis, access, supply and action time. Use the distribution and shortest credible window. A technically detectable failure mode can still leave no practical opportunity to intervene.

Un signal précoce doit laisser le temps d’agir.

IAM Syllabi v2.0 pp. 16–18, topic 8.02

Select interventions by function, failure consequences and failure behaviour. RCM evaluates functional failures and suitable tasks; condition-based maintenance needs a detectable warning and sufficient lead time to act. Reliability is probability of performing the required function under stated conditions for a specified time; with a constant hazard assumption, R(t)=exp(−λt). MTBF is operating exposure divided by failures for a repairable population; MTTR is restoration time per repair under the chosen boundary. Inherent availability is approximately MTBF/(MTBF+MTTR) for a simple steady-state repairable model. Operational availability also includes relevant delays. Inventory planning weighs demand, lead time, service level, carrying cost and obsolescence; use actual stockout and failure data.

**Example** · An asset runs 1,200 hours with six failures and 60 hours of active repair. MTBF=200 h, MTTR=10 h and simplified inherent availability=95.24%. If logistics adds 120 h downtime, observed operational availability over 1,380 total hours is 86.96%.

**Exam trap** · Do not use the constant-hazard model when age-related failure dominates or assume inherent availability equals observed service readiness.

**A repairable unit runs 900 hours and is down for 100. Ten failures require 30 active repair hours. Explain two availability figures.**

<details><summary>Compare your answer</summary>

Mean uptime per failure is 90 hours and active repair averages 3. A simplified inherent availability is 90/93 = 96.77%. Observed availability over the required period is 900/1,000 = 90%. Investigate the remaining 70 hours before optimising repair technique. Spares and administrative delays may dominate.

</details>

### 8.03 · Capacity, utilization and asset rationalization (M8-D03)

#### Prove a consolidation can survive peak load

*Diploma · IAM Qualifications Syllabi v2.0 · 8.03 · p. 17*

Two inspection rooms serve the same area. Retiring one frees funds for a digital project, but that project will also take specialists off the roster. Map the original service specification, current demand by shift and work that can move between rooms. Include buffers, service deadlines and disruptions. A standby room with low use may still provide recovery capacity.

After consolidation, booking can release 36 items per day, testing can handle 32 and final acceptance can handle 30. For jobs requiring all three stages, sustainable daily output cannot exceed the smallest capacity, 30, even before variability. Demand of 28 fits on average. During implementation, acceptance falls to 24 for five days. The queue grows by (28 − 24) × 5 = 20 items. At 30 per day afterwards, only 2 slots a day clear the backlog.

Compare temporary support, staggered implementation and keeping both rooms against cost, waiting-time risk and resilience. Define the trial period, who can stop the transition and the criteria for releasing the redundant site. Retain spares for surviving equipment and verify supplier support. After implementation compare net savings, actual delays and resilience with the approved case including effects on the digital project.

**Would ten days of normal operation always restore compliance?**

<details><summary>Check your reasoning</summary>

Ten days is the arithmetic minimum to clear 20 items at two spare slots per day. Demand surges, unavailable staff and delivery delays increase it. Clearing a queue cannot undo a missed deadline. Assess individual job ages and test the transition against the required service window before closure.

</details>

**Capacity balance**

Estimate sustainable throughput after downtime, mix and staffing. Locate the bottleneck and inspect downstream blocking. Spare capacity at another step cannot compensate unless work can actually move there.

La capacité dépend du poste contraignant.

IAM Syllabi v2.0 pp. 16–18, topic 8.03

Define demand profile, effective capacity, bottleneck resources and reserve policy. Distinguish theoretical capacity from sustainable capacity after maintenance, staffing and availability losses. Utilization is actual output or occupied time divided by the defined capacity; a high rate can increase queues and reduce recovery capability. Assess peak and seasonal loads, alternate resources and common dependencies. Compare consolidation, sharing, reconfiguration, process improvement and retirement under normal and disruption scenarios. Track realized service and costs after rationalization.

**Example** · Two stations each have capacity for 500 jobs annually, but peak weeks and shared specialist labour constrain output. Before closing one, simulate outage and peak requirements; annual averages alone may miss service failure.

**Exam trap** · A reserve asset can create resilience even if utilization is low.

**Three stations in sequence can process 12, 8 and 10 jobs per hour. Where should investment go?**

<details><summary>Compare your answer</summary>

The current ceiling is eight with sufficient demand and no other losses. Increasing the middle station to 11 moves the constraint downstream and raises the theoretical ceiling to ten. Verify actual mix, downtime and queue behaviour. Removing apparent spare capacity upstream could undermine recovery after disruptions.

</details>

### 8.04 · Renewal, life extension and retirement strategy (M8-D04)

#### Compare a temporary extension with immediate renewal

*Diploma · IAM Qualifications Syllabi v2.0 · 8.04 · p. 17*

A transport fleet needs service for four more years. A refurbishment costing 24,000 covers two years if technical review confirms continued suitability. The remaining two years require a rental at 18,000 per year. Immediate replacement costs 65,000 with a forecast sale receipt of 12,000 after four years. At zero discount with equal operating and withdrawal costs the bridge costs 24,000 + 2 × 18,000 = 60,000. Replacement costs 65,000 − 12,000 = 53,000.

Test the residual value, rental availability and handover risk. Check that the replacement can be commissioned before the current approval expires. For any extension define monitoring, intervention limits, responsible authority and a fallback if conditions deteriorate. Track actual deterioration and extra downtime against the extension case.

Before retirement establish an approved receiving route, competent control of hazards, responsibility for data and documentation and criteria for reuse. Disclose known defects to the recipient. Reconcile serial numbers, custody, treatment evidence and financial records. Verify residual liabilities and recipient performance rather than treating transfer of possession as the last control.

**How low could the sale receipt fall before replacement loses its cost advantage?**

<details><summary>Check your reasoning</summary>

Solve 65,000 − receipt = 60,000. The options tie at 5,000. Below that amount the bridge is cheaper under the stated assumptions. If the bridge is technically inadmissible, a favourable price cannot restore its eligibility.

</details>

**Responsible retirement**

Reconcile physical identity, custody transfer, approved destination, outstanding liabilities, residual data and ledger changes. Verify completion against the retirement plan. Removing the EAM record first can destroy the audit trail.

La sortie physique et administrative doit rester traçable.

IAM Syllabi v2.0 pp. 16–18, topic 8.04

Build renewal profiles from condition, degradation, functional performance, supportability, risk, demand and legal constraints. Use condition trends and uncertainty rather than age alone. Evaluate repair, refurbishment, modification, replacement and retirement over a suitable horizon; include transition and decommissioning. Life extension requires a documented technical assessment and approved limits and monitoring, not just deferred capital. Where remaining useful life is uncertain, set inspection or decision triggers. Retirement should address safe withdrawal, hazardous materials, reuse or disposal, data retention and financial reconciliation. Compare actual outcomes to renewal assumptions.

**Example** · A critical unit is unsupported after year ten although its condition is good. Assess availability of qualified parts and contingency, then consider planned replacement or approved life extension before support failure.

**Exam trap** · Life extension is not a generic authorization to exceed a manufacturer's or legal limit.

**Support ends in 18 months. Procurement takes 12 months and acceptance another four. How much flexibility remains?**

<details><summary>Compare your answer</summary>

Work backwards from required accepted service. Sixteen sequential months leave two months for approval and contingency. Map dependencies, data handover, exit obligations and delays. A life-extension option needs evidence of supportability throughout the bridge period, including competent staff and parts.

</details>

### 8.05 · Performance measures, benchmarking and improvement (M8-D05)

#### Read performance in three layers

*Diploma · IAM Qualifications Syllabi v2.0 · 8.05 · p. 17*

An organisation wants reliable service. First establish condition by a repeatable assessment using the same grading criteria across sites. Next measure function, such as loss of service per operating hour. Finally check the work process, such as the share of high-priority actions verified by the due date. A deteriorating condition score may precede service loss. A high action completion rate can coexist with poor asset performance.

The baseline records 6 failures in 3,000 running hours. After a maintenance change there are 8 in 6,000. Per 1,000 hours these are 6 × 1,000 / 3,000 = 2 and 8 × 1,000 / 6,000 ≈ 1.33. The apparent fall is one third. Establish consistent failure definitions and compare operating load, age and reporting changes before claiming a causal gain. Small counts warrant caution.

For each corrective action record its owner, predicted change, due date, evidence of implementation and date for checking service impact. Escalate a missed milestone separately from an intervention that failed despite timely completion. An unsuitable task calls for a procedure review. Demand exceeding the design assumption can require a revised strategy and policy review.

**Failure rates fall but service loss rises from 12 to 36 hours in the same periods. What should the review address?**

<details><summary>Check your reasoning</summary>

The service burden rose from 12/3,000 × 1,000 = 4 to 36/6,000 × 1,000 = 6 lost hours per 1,000 running hours. Investigate restoration delays and severity by event. Retain the frequency measure alongside the outcome that matters to users.

</details>

**Performance review**

Agree a failure definition, time at risk, observation period and exclusions. Compare similar duty and age strata and show uncertainty for small counts. A rate still cannot identify the cause of divergence.

Utilise un dénominateur d’exposition comparable.

IAM Syllabi v2.0 pp. 16–18, topic 8.05

Start with the objective, then define the metric precisely: population, period, numerator, denominator, data source, owner, target and response threshold. Balance leading controls, lagging outcomes, service, quality, cost, risk and sustainability. Benchmark only against comparable duty, asset type, measurement boundary and context. Use trends and segmentation to understand differences; investigate data changes and special causes before action. A dashboard should identify decisions and accountability, not merely display numbers. Review unintended incentives and prevent gaming such as closing jobs without acceptance evidence.

**Example** · 90 of 100 due jobs were completed on time; 10 late jobs were later closed. On-time compliance stays 90% for that period under the original definition. Reporting 100% closed conflates completion and timeliness.

**Exam trap** · A KPI denominator should not be changed after the period to improve performance.

**Site A has 12 failures in 6,000 hours. Site B has 15 in 10,000. Which performs better?**

<details><summary>Compare your answer</summary>

Rates are 2 and 1.5 failures per 1,000 hours. B has the lower observed rate despite more events. Check definitions, duty severity, age, censoring and statistical uncertainty before assigning superiority. Compare like-for-like strata or standardise both to a common workload mix.

</details>

### 8.06 · Root cause analysis and reliability learning (M8-D06)

#### Investigate a suspected batch defect

*Diploma · IAM Qualifications Syllabi v2.0 · 8.06 · p. 17*

Several replacement seals leak. The immediate failure mode is leakage. Loss of delivered capacity is the effect. A suspected material change is a hypothesis. Agree the investigation lead, protect affected operations under local authority and preserve the original parts, work records, photographs, batch labels and operating history. Interview operators and maintainers to reconstruct what happened and when.

Batch A had 6 failed units among 60 exposed. Batch B had 3 among 150. For comparable duty and follow-up, the proportions are 10% and 2%. Their ratio is 5, an association that justifies investigation. If all A units were installed at a hotter site, compare like temperatures and verify installation, material and exposure history before attributing the difference to manufacture.

Ask the supplier to test the proposed physical mechanism against unaffected samples. If a change was introduced without review, address the item, the procurement change process and the installation procedure. Assign responsibility, verify adoption and check future cohorts for recurrence. Share the finding with other sites using the same specification.

**What if only failed units have recorded batch numbers?**

<details><summary>Check your reasoning</summary>

Rebuild the exposed population from issue records, installation logs and inventory reconciliation. Without denominators, six returns versus three cannot establish relative risk. Label unknown batch assignments and test whether plausible reassignment would alter the decision.

</details>

**Causal investigation**

Ascertain both failed and nonfailed units, exposure and changes in detection. Compare rates by batch under comparable use. Preserve component evidence and test the proposed physical mechanism before changing the design.

Les unités intactes comptent aussi dans l’enquête.

IAM Syllabi v2.0 pp. 16–18, topic 8.06

Use evidence-led failure investigation to separate symptoms, modes, effects and causes. Apply methods proportionate to complexity: timeline, Pareto, fishbone, 5 Whys, FMEA or fault tree. A fishbone generates hypotheses, not confirmed causes; a fault tree explores logic combinations and assumptions. Quantify frequency and consequences with exposure-adjusted data where possible. Identify common-cause patterns and examine design, maintenance, operational and organizational factors. Specify corrective actions with owners, dates and verification measures. Share transferable findings across asset classes and update job plans, specifications and risk registers through controlled processes.

**Example** · A repair category accounts for 60% of failures but only 10% of lost service hours. A second category causes fewer failures but most downtime. Prioritization depends on the objective, not the count Pareto alone.

**Exam trap** · Five Whys is not a requirement to stop at exactly five questions or force a single cause.

**Repeated leakage stops after training and a seal redesign introduced together. What can be claimed?**

<details><summary>Compare your answer</summary>

Estimate change per cycle with uncertainty and verify stable reporting. The bundled intervention may be associated with improvement. Its two effects cannot be separated from a single before-and-after contrast. Seek evidence from installation quality, material examination or a controlled engineering comparison. Track recurrence beyond the old typical failure interval.

</details>

### 8.07 · Quality assurance, control and continuous improvement (M8-D07)

#### Test whether the quality control actually works

*Diploma · IAM Qualifications Syllabi v2.0 · 8.07 · p. 17*

An EAM report counts a job as complete whenever an attachment exists. An audit finds blank PDFs. Define acceptable evidence with the receiving team, including the correct asset identity, applicable procedure revision, result and authorised decision. A check on one attachment is output control. Assurance asks why the process allowed invalid evidence and whether its prevention is reliable.

Trace a defective file back to its source. If a mobile form accepts a blank export, reproduce the error with a test record. Pilot a controlled template, meaningful validation and an exception route for failed uploads. Verify valid records still pass. Train reviewers to recognise a plausible but irrelevant document.

Use a fresh sample across shifts and devices after release. Count invalid records per completed job under the same definition as before. Monitor processing delays, records awaiting synchronisation and unreported work so the defect cannot simply move out of sight. Assign an owner to review exceptions and reopen the investigation if the failure returns.

**The defect count falls from 12 in 300 files to 5 in 100. Should the change be signed off?**

<details><summary>Check your reasoning</summary>

The rate rose from 12/300 = 4% to 5/100 = 5%. The lower count is explained partly by fewer opportunities. Review sample mix and uncertainty, investigate remaining mechanisms and gather further evidence before claiming success.

</details>

**Quality assurance**

Select later work across shifts after the new control has operated. Trace versions, observe use and compare recurrence by opportunity. A single corrected file demonstrates correction rather than durable prevention.

Vérifie l’efficacité après plusieurs occasions de récidive.

IAM Syllabi v2.0 pp. 16–18, topic 8.07

Quality assurance designs processes and competence to produce reliable outcomes; quality control verifies outputs against criteria. Use PDCA for iterative improvement and DMAIC when a measurable chronic process problem requires structured analysis. Establish a reliable baseline and operational definitions; analyze causes, pilot changes and create a control plan. Distinguish common-cause variation from special-cause signals with suitable time-series methods; avoid reacting to every fluctuation. Use standard work, error-proofing and verification to sustain results. Evaluate safety and service balancing measures during improvements.

**Example** · A work-order cycle time varies around five days. A pilot reduces average time but also increases missing acceptance records. The project is not successful until quality is protected and the new process is stable.

**Exam trap** · Faster execution is not improvement if defects or risk increase.

**An independent random sample of ten accepted items shows no defects. Does it demonstrate a defect rate below 1%?**

<details><summary>Compare your answer</summary>

With independent random items and a true 1% rate, the probability of observing zero is 0.99¹⁰ ≈ 90.4%. This sample gives little assurance against that rate. Define acceptable risk and sampling design before inspection. Supplier process assurance and product inspection complement each other.

</details>

### 8.08 · Workforce capability and resource planning (M8-D08)

#### Assess the person who accepts a repaired asset

*Diploma · Further reading · IAM Competences Framework v3 (2014), part 1, unit 5.1, E5.1.4 and part 2, §2.5*

A service manager must choose who can accept a repaired unit on nights. Begin with the decision and its consequences. Describe the evidence the person must interpret, the limits of their authority and the exception they must recognise. Distinguish understanding the acceptance rule, applying it under pressure and holding a current local delegation. A training record alone cannot establish all three.

Select naturally occurring evidence, such as completed work records and an observed handover. Add a controlled simulation for a rare exception. Check whether the individual actually made the decision recorded under a shared team account. Use several types of evidence over time, increasing the evidence sought when an incorrect release carries greater consequences. These are illustrative assessment choices, not a prescribed IAM sample size.

**A technician passes a written test but accepts a record that refers to a different serial number in the simulation. What should the assessor record?**

<details><summary>Check your reasoning</summary>

Describe the missed identity mismatch and its effect on the decision. Retain the written result as evidence of knowledge. Keep this decision supervised until targeted practice and a fresh observation demonstrate the missing skill. Review system design as well if the interface obscures asset identity.

</details>

#### Justify additional skill coverage by shift

*Diploma · IAM Qualifications Syllabi v2.0 · 8.08 · pp. 17–18*

A new service commitment requires 18 specialist jobs of two hours each and six hours of review every week. Demand is 18 × 2 + 6 = 42 specialist hours. Two authorised staff can provide 24 and 20 net hours. Overall capacity appears sufficient. On Friday, however, 12 hours must be delivered and only eight are available.

Separate work that can move earlier from work tied to Friday. Compare reassignment of qualified staff, supervised development and prequalified external support. Show management the remaining gap by day, consequences for service and cost of each option. Verify that shifting staff does not create an equivalent exposure elsewhere.

For each task define competence, evidence, assessor and authority to allocate. Observe normal work and an exception after practice, document feedback and agree a reassessment date. During transition nominate a shift lead and explicit handovers. Monitor backlog, rework and fatigue as well as total hours.

**A trainee attends a course and can cover six hours on Friday. Can the four-hour deficit be closed immediately?**

<details><summary>Check your reasoning</summary>

Only if assessment and authorisation cover the actual work and any required supervision is available. If training uses four hours of the only specialist’s time with no independent output, capacity may fall temporarily. Document the bridging arrangement and the date when independent deployment is expected.

</details>

**Competence deployment**

Define task conditions and standards, identify gaps and arrange practice with supervision where required. Observe both routine and exception handling. Training attendance records exposure to content, not successful execution.

Évalue la capacité à agir dans la situation réelle.

IAM Syllabi v2.0 pp. 16–18, topic 8.08

Estimate demand in work hours by task, complexity, competence and time window. Compare against effective available hours after leave, training, emergency cover and other obligations. Identify skill bottlenecks separately from total headcount. Build a competence matrix with required role, verified level, authorization, expiry and development plan; attendance is not the same as competence. Use succession, cross-training and qualified contracting to reduce single-person dependencies. Monitor workload, fatigue, quality and service performance. Review changes in technology and work mix and update capability forecasts.

**Example** · Four staff each have 120 effective hours per month, but only one is authorized for a task requiring 150 hours. Total capacity is 480 hours, yet the specialist bottleneck is 30 hours. Arrange approved capacity or change schedule.

**Exam trap** · Nominal staffing and effective competent capacity are not equivalent.

#### Workforce evidence and competence transfer

The IAM framework groups 27 units under seven roles. They cover policy, strategy, planning, implementing plans, developing capability, improving risk and performance, and managing knowledge. Roles describe work. One job can combine several roles and one role can span departments.

Start with a consequential task such as deciding whether evidence supports closing a nonconformity. Define the expected outcome, conditions, authority and performance criteria. Gather observed work, a representative document and an explanation of what would change the decision. A knowledge quiz supports only part of that judgement.

Map required coverage by shift, including absence and supervision. Separate a competence gap from a capacity gap. Training can improve judgement but cannot create two simultaneous people from one qualified individual. Retain knowledge by requiring the learner to teach back a difficult exception and by reviewing decisions after deployment.

**Everyone passed the course but only one employee is authorised to approve exceptions. What intervention is justified?**

<details><summary>Compare your answer</summary>

Identify the authority bottleneck and its consequences. Assess candidates against the relevant criteria and arrange formal delegation where appropriate. Until coverage exists, plan around the real constraint. Attendance alone does not grant authority.

</details>

IAM Competences Framework, 2014 overview · IAM syllabus 8.08

**Six technicians have 1,600 rostered hours each. Only 75% is available for planned work. Demand is 7,500 hours.**

<details><summary>Compare your answer</summary>

Effective supply is 7,200 hours, leaving 300 unmet. Then break the schedule down by qualification, location and shift. Aggregate capacity can conceal a specialist shortfall. Avoid subtracting the same training allowance twice. Verify competence through observed work as well as credentials.

</details>

### 8.09 · Compliance, ethical decisions and assurance (M8-D09)

#### Trace an obligation from change notice to field evidence

*Diploma · IAM Qualifications Syllabi v2.0 · 8.09 · p. 18*

A fictional service contract changes the evidence required after overhaul. Record the source, version, effective date, affected sites, applicability decision, owner and required proof. Keep legal obligations, contractual terms and voluntary ethical commitments distinguishable. Verify local interpretation with the appropriate authority. A clause in this example does not establish a legal requirement elsewhere.

Translate the requirement into instructions, approvals and accessible tools. Check whether subcontractors, open work orders and offline copies are affected. Support implementation with examples and a route for reporting unclear cases. Consider stakeholders who rely on service continuity or accessible information even where contract wording is silent.

Sample completed work on either side of the change date and compare actual practice with the applicable version. Where evidence is missing, assess exposure and escalate within authority. Preserve the original record. Correct affected cases through an authorised process, investigate why old templates remained available, change document control and audit later jobs for recurrence.

**A manager proposes backdating missing approvals to avoid a poor audit result. What should the reviewer do?**

<details><summary>Check your reasoning</summary>

Preserve the distinction between the original event and any later assessment. Record the gap, seek genuine contemporaneous evidence and use the designated escalation route. Check whether incentives or missing system access drove the omission. A new review must show its actual date and scope.

</details>

**Compliance assurance**

Verify jurisdiction, applicability, effective date and authorised interpretation. Translate each obligation into controls and sample performance. Record ethical concerns and social impacts separately where they exceed legal minima.

Vérifie le champ d’application et la preuve du respect.

IAM Syllabi v2.0 pp. 16–18, topic 8.09

Identify applicable legal, contractual, technical and internal obligations for each asset class and activity; do not assume one jurisdiction's requirements apply everywhere. Translate obligations into procedures, competence, inspection, records and escalation. Establish monitoring and evidence, assign accountable owners and review changes. Where nonconformity occurs, contain consequences, correct and investigate causes, report as required and verify effectiveness. Ethical decision-making requires transparency about risk, conflicts of interest, data manipulation and affected stakeholders. Independent assurance should be proportionate to criticality. Management review considers systemic weaknesses, resources and improvement priorities.

**Example** · A contractor offers a shortcut that would save time but omits required evidence. Decline unauthorized deviation, escalate the constraint and seek a compliant alternative rather than hiding the exception.

**Exam trap** · A financial benefit cannot make an unlawful or unauthorized action acceptable.

**A manager proposes backdating missing inspections because the equipment looks sound. What should the record show?**

<details><summary>Compare your answer</summary>

Distinguish unknown history from confirmed failure. Preserve the evidence gap and record actual verification dates, affected assets and accountable decisions. Escalate under the applicable governance process. Examine why the exception arose and independently test corrective action. Current condition cannot establish past completion.

</details>

### Reliability and DMAIC

**A repairable unit operates 1,000 hours and experiences five failures. Total corrective restoration time is 50 hours. During the same reporting month 90 of 100 due PM tasks are completed on time. Calculate MTBF, MTTR, simplified inherent availability and PM compliance. Propose a DMAIC project.**

<details><summary>Compare your answer</summary>

MTBF = 1,000/5 = 200 operating hours. MTTR = 50/5 = 10 hours. Inherent availability ≈ 200/(200+10)=95.24% assuming the simplified model. PM compliance = 90/100=90%. Define the readiness problem; measure failure modes, duration and overdue work; analyze causes with evidence; pilot effective interventions; control via standard work, owner, KPI and response thresholds. Include logistics and administrative downtime for operational availability. Do not infer causation from a KPI correlation.

</details>

## M9 · Managing Change in Asset Management Systems and Capabilities

### 9.01 · Organizational design and roles (M9-L01)

#### Design authority for the transition as well as the destination

A central function can pool expertise and set common standards. Local teams can respond to operating conditions. A matrix shares resources across both lines and needs explicit conflict resolution. Choose by risk, geography, speed, scarce skills and the cost of inconsistent decisions.

Map decisions and handoffs before drawing reporting lines. For each critical activity specify who performs the work, who accepts the result, who must be consulted and who needs notification. Compare current and required capability across people, processes, technology and incentives. Plan interim authority, coaching, cover and verification as well as the final structure.

A central team now defines preventive task standards while sites schedule work. A missed window exposes a gap between planning and execution. Define who escalates a conflict, the evidence required for authorised change and a response time. Pilot one site and test absence of the usual supervisor. Track overdue critical tasks, overrides, user feedback and service outcomes after transition.

*IAM Syllabi v2.0 · 9.01 · p. 19*

**A pilot works only when the project manager manually fixes every exception. What is missing?**

<details><summary>Check your reasoning</summary>

A sustainable operating capability. Identify exception types, train and authorise permanent owners, provide escalation and repeat the trial without extraordinary project support.

</details>

Review current structure, decision rights, process interfaces and competency gaps. Define future roles and responsibilities using a tool such as RACI; assign a clear accountable owner for each decision. Align governance, resources, incentives and escalation. Implement changes in controlled phases with stakeholder consultation, training and monitoring.

**Example** · A maintenance planner, asset owner and local EAM administrator have different duties; define who approves changes and who configures them.

**Exam trap** · Avoid giving multiple people unclear accountability or assuming software solves organizational conflict.

### 9.01 · Change impact, deployment and assurance (M9-L02)

#### Separate management of change from organisational adoption

*GFMAM Landscape v3.0, §§2.5 and 4.5, pp. 26 and 56–57*

Management of change identifies a proposed alteration and controls its consequences for assets, processes and supporting arrangements. Organisational change management develops the willingness and ability to work differently. A technically approved change can fail through poor adoption, and a popular change can still compromise a dependency.

Consider changing an EAM validation rule. Establish the baseline and affected assets, interfaces, reports and current work. Review risks, approval, test scope, rollback and exception ownership. In parallel identify affected roles, workload, incentives, communication and practice needs. Include temporary overrides and expiry dates.

After deployment, reconcile transactions, measure exception volumes and observe how staff perform the task. Review whether the outcome improved and whether new workarounds appeared. Hand responsibility to the permanent owner and retain a decision trail for future changes.

**The pilot shows 100% attendance but a growing queue of manual reviews. Which review is required?**

<details><summary>Check your reasoning</summary>

Investigate both tracks. Test the rule against actual data and capacity, then observe whether staff know when and how to resolve exceptions. Attendance cannot distinguish a technical defect from an adoption problem.

</details>

Define why change is needed, affected processes, people, systems, data and risks. Establish sponsor, baseline, communication, impact assessment, pilot, training, acceptance, transition, rollback and benefit tracking. Manage technical configuration through authorized change control; distinguish testing from production. Review post-implementation issues and stabilize.

**Example** · An EAM workflow change is tested with representative users and known edge cases before approved release.

**Exam trap** · Go-live is a milestone, not proof of sustained benefits.

### 9.02 · Culture, engagement and leadership (M9-L03)

#### Read culture through everyday choices

Culture is visible in what people do when priorities collide. Formal procedures, leadership behaviour, incentives, time pressure and responses to bad news all shape behaviour. A low reported incident count can reflect a genuine improvement or reluctance to report.

Interview several shifts, observe exception handling and examine whether reported problems receive a response. Protect reporting channels, address conflicting targets and show what changed after feedback. Assess capability against the organisation’s needs and repeat observations over time. The IAM Pathway v3 supports a contextual assessment of maturity.

*IAM Syllabi v2.0 · 9.02 · p. 19 · Anatomy §§6.1–4, 7.4.2*

**Reports increase immediately after introducing a trusted reporting route. Is performance worse?**

<details><summary>Check your reasoning</summary>

Separate changes in detection and reporting from changes in exposure and severity. Review comparable outcomes and evidence of action before interpreting the count.

</details>

Culture shapes how people actually make decisions. Leaders demonstrate priorities through consistent behaviour, resources, recognition and response to bad news. Engage stakeholders early, explain why changes matter, address workload and trust, and encourage reporting and learning. Measure behaviour and outcomes rather than attendance alone. Reinforce changes through standard work and coaching.

**Example** · Operators are more likely to record defects if reporting leads to timely action rather than blame or duplicated paperwork.

**Exam trap** · Resistance can reveal poor process design; it is not always unwillingness to change.

### 9.01 · Organization design, change and capability transition (M9-D01)

#### Redesign a handover before changing the organisation chart

*Diploma · IAM Qualifications Syllabi v2.0 · 9.01 · p. 19*

An HxGN EAM project centralises job plan administration. Map actual decisions on recent changes. Measure time waiting for approval, conflicting instructions, missing owners and rework. Interview staff across shifts. Distinguish a poor allocation of authority from a simple access problem. A new team will not resolve a broken permission by itself.

For a proposed local exception, the local engineer can assemble the justification, a designated asset owner decide within authority, and an administrator implement the approved version. A separate reviewer can compare the live configuration against the decision. Define who can decide during absence and which conflicts need escalation. These are illustrative organisational choices, independent of software defaults.

Walk a routine request, a rejected change and an emergency exception through the proposed roles. Consult affected teams, agree competence and resource changes, pilot with limited scope and reconcile outstanding requests before cutover. Retain the previous version and a rollback owner. Review unresolved decisions and defects after the first operating cycle.

**Approval time falls but two different job plans reach the field. Is the redesign effective?**

<details><summary>Check your reasoning</summary>

Faster authorisation improved one handover. Trace publication, version withdrawal, local cache refresh and acknowledgement. Assign the missing distribution decision, retest the affected path and verify which version crews actually use.

</details>

**Organisational design**

Map current and future accountabilities at the point where work crosses teams. Test a conflict, an absence and an urgent change. Align system permissions to real delegations and review unresolved handoffs after rollout.

Teste les responsabilités quand une exception survient.

IAM Syllabi v2.0 pp. 19, topic 9.01

Map current responsibilities, decision bottlenecks, duplicated work and interfaces. Define the desired operating model from strategic objectives rather than starting with an organization chart. Assign accountability, authority, required competence and escalation; RACI can clarify who is responsible, accountable, consulted and informed. Assess affected people, processes, technology and records, and identify transition risks. Create phased implementation, communication, training, pilots, acceptance and fallback. Ensure managers have resources and authority to sustain the new model. Monitor process outcomes, adoption, rework and unresolved decisions; adapt based on evidence.

**Example** · A new centralized asset team owns standards while local teams execute work. Explicitly define who approves local exceptions, updates master data and accepts maintenance risk; test handovers in a pilot.

**Exam trap** · A RACI matrix without authority or resources will not resolve accountability gaps.

**Central engineering issues standards while sites control delivery. Who resolves departures?**

<details><summary>Compare your answer</summary>

Separate standard ownership, local implementation, technical evaluation and authority to accept exceptions. Define decision limits and a time-bound concession process with compensating measures and review dates. Test the design using a real conflict between outage access and a central requirement.

</details>

### 9.02 · Culture, leadership and sustained adoption (M9-D02)

#### Observe culture when a performance target is at risk

*Diploma · IAM Qualifications Syllabi v2.0 · 9.02 · p. 19*

A director wants reliable service and early disclosure of weak signals. Supervisors earn recognition for a low defect count. Under pressure, deferring a report can be locally rational even if it increases future downtime. Explain the organisational benefit of early reporting through a specific case where advance notice allowed planned intervention.

Describe observable expectations. A technician records a concern, the supervisor acknowledges it, the owner triages it and the originator receives feedback. Invite teams to identify friction and test the revised process. Managers demonstrate the new norm by allocating investigation time and reviewing difficult disclosures fairly. Align recognition with honest reporting and verified resolution.

Observe handovers and trace a sample of disclosures through decisions. Combine confidential feedback, unresolved issues by age, repeat failures and service outcomes. Compare shifts exposed to different workloads. En français, le nombre de signalements dépend aussi de la confiance dans le dispositif.

**Reports double after the intervention. What would distinguish increasing trust from worsening condition?**

<details><summary>Check your reasoning</summary>

Compare reports per unit of exposure with independent condition observations, near-term response and later failures. More reports with stable inspected condition and earlier intervention support a change in disclosure. A deterioration in physical indicators invites another explanation. Check both before assigning cause.

</details>

**Organisational culture**

Follow reported concerns through management decisions and feedback. Interview people who did not report, compare incentives and observe whether corrective action followed. Stated values can diverge from rewarded behaviour.

Observe les réactions aux alertes réelles.

IAM Syllabi v2.0 pp. 19, topic 9.02

Culture is reflected in actual choices when targets conflict, not slogans. Identify the behaviours needed for value, safety, collaboration and learning: report defects, use evidence, protect critical controls and consider lifecycle consequences. Diagnose current incentives, trust, workload and capability. Engage leaders and users in designing feasible changes, provide coaching and practical tools, and align performance measures and recognition. Establish feedback loops and psychological safety for reporting problems while maintaining accountability. Monitor behaviour and outcomes such as correct workflow use, issue resolution and cross-functional decisions; revisit barriers after implementation.

**Example** · Users bypass a digital workflow because it duplicates paper and increases work. Observe their tasks, remove unnecessary duplication where authorized, demonstrate benefits and verify correct use rather than simply mandating more training.

**Exam trap** · Attendance, logins and communications are activity indicators, not proof of sustained culture change.

#### Why a technically sound change stalls

Operators bypass a new fault screen because reporting a fault lowers the site’s availability bonus. Training explains the screen but leaves the incentive untouched. Map the formal workflow and the consequences people experience when they actually follow it.

Compare reported defects with independent observations, repeat failures and the time taken to act. A short-term increase in reports may reflect better reporting. Interview people who use and avoid the system. Separate missing access, workload, fear of blame and unclear ownership before choosing a response.

Pilot a revised measure with a balancing indicator such as unresolved high-consequence findings. Agree what evidence would justify wider rollout, pause or rollback. Compare representative shifts and record how managers respond to bad news.

**Reports increase, independent observations are unchanged and verified closure time falls. Has reliability improved?**

<details><summary>Compare your answer</summary>

The evidence supports improved reporting or response more directly than improved asset reliability. Follow failures per exposure under comparable duty before making a reliability claim.

</details>

IAM syllabus 9.01–9.02 · Pathway v3 overview

**Near-miss reports double after a new reporting process. Has culture deteriorated?**

<details><summary>Compare your answer</summary>

Observed reports reflect both event frequency and willingness to report. Compare exposure, independent observations, severity, response quality and closure feedback. Interview non-reporters and check for retaliation concerns. Reward useful learning and verified action to avoid incentives to suppress reporting.

</details>

### Change and adoption

**A new digital inspection workflow is technically ready but users continue paper records. Build a change plan: stakeholder map, RACI, pilot, communications, training, measurement and rollback.**

<details><summary>Compare your answer</summary>

Sponsor owns business outcome; process owner is accountable for workflow design; authorized administrator configures; users and safety specialists are consulted; affected teams informed. Discover why paper persists (usability, trust, duplication, access or competence). Pilot representative scenarios, train and assess users, reconcile records, verify controls and approve transition with fallback. Measure correct workflow completion, rework, turnaround and readiness, not just logins. Review issues and reinforce standard work.

</details>

## M10 · Contractor and Supplier Management

### 10.01 · Sourcing strategy and supplier criticality (M10-L01)

#### Design a sourcing strategy for a critical dependency

A make-or-buy choice compares internal capability and external supply over the service horizon. Consider market depth, demand volatility, asset knowledge, switching effort and the cost of rebuilding internal competence. Buying a service can lower fixed commitments while increasing dependence on one provider.

Define measurable service levels, acceptance, access to information, subcontractor control, escalation, improvement and exit assistance. Pair rewards for speed with verified quality to avoid premature closure. Test stock and recovery arrangements periodically. Plan expiry far enough ahead for a successor to qualify.

*IAM Syllabi v2.0 · 10.01 · p. 20 · Anatomy §7.5.8*

**A supplier achieves every response target but repeated failures increase. Which definition needs review?**

<details><summary>Check your reasoning</summary>

Check whether the contract rewards acknowledgement or first attendance instead of lasting restoration. Measure repeat faults over a stated exposure window and examine root cause with the supplier.

</details>

Segment suppliers by criticality, spend, substitutability and risk. Define service and technical requirements, evaluate competence, capacity, financial resilience, quality, safety, sustainability and lifecycle support. Choose sourcing model and contingency appropriate to risk; verify alternatives rather than assuming interchangeability.

**Example** · A single-source proprietary component needs an obsolescence and continuity plan even if annual spend is small.

**Exam trap** · Supplier spend is not a reliable proxy for criticality.

### 10.01 · Contracts, SLAs and performance (M10-L02)

Specify scope, deliverables, acceptance tests, service levels, evidence, pricing, roles, escalation, change control, data ownership, warranties, safety and exit arrangements. SLAs define measurable service expectations such as turnaround or uptime; distinguish outcomes from effort. Monitor performance and enforce fair corrective actions; retain an audit trail.

**Example** · A calibration contract requires traceable certificates, defined turnaround and an escalation route for nonconforming results.

**Exam trap** · A penalty clause does not ensure service recovery; verify contingency and performance.

### 10.02 · Quality assurance and supplier development (M10-L03)

#### Build confidence in supplier output before and after acceptance

Quality planning defines what conformity means. Assurance examines whether the processes can deliver it consistently. Control tests outputs. A supplier certificate can support selection, but its scope and date matter. It cannot replace acceptance evidence for a specific item.

Translate service risk into specifications, competence requirements, traceability, inspection plans and change notification. Decide which stages merit witness or hold points and who may release them. Sample according to consequence and process performance. A sampled pass leaves residual uncertainty. Include subcontractors, substitutions, tooling changes and records in oversight.

A calibration report uses the right asset ID but the wrong measurement range. Contain affected results and determine which decisions relied on them. Assess scope back to the last reliable evidence. Ask the supplier to correct the report, explain the process failure and demonstrate controls on subsequent batches. Track repeat nonconformity and time to effective resolution.

*IAM Syllabi v2.0 · 10.02 · p. 20*

**What distinguishes supplier development from repeated rejection?**

<details><summary>Check your reasoning</summary>

Agree a measurable capability gap, support a process change, set milestones and verify sustained results on independent output. Maintain an alternative supply plan while performance remains uncertain.

</details>

Set acceptance criteria, inspection or sampling plans, competence requirements and evidence. Evaluate defects, delivery failures and process deviations. Use supplier corrective action, root-cause analysis, joint improvement and verified follow-up. Apply risk-based oversight; independent verification may be required for critical outcomes. Review contracts and alternatives if performance remains unacceptable.

**Example** · A recurring defect in supplied parts requires containment, traceability of affected lots and a verified corrective action, not merely a credit note.

**Exam trap** · A supplier certificate does not eliminate the need for appropriate acceptance evidence.

### 10.01 · Supplier strategy, contracting and performance governance (M10-D01)

#### Choose a contract and prove the fallback

*Diploma · IAM Qualifications Syllabi v2.0 · 10.01 · p. 20*

A low-price calibration service controls release of several test benches. Trace what stops if delivery fails, how long reserves last and how long a substitute would take to qualify. Identify upstream laboratories used by competing bidders. Two logos may conceal one technical dependency.

Specify the instruments, scope, ranges, tolerances, records and response to an out-of-tolerance result. Evaluate sample deliverables and capacity alongside competence, financial resilience, applicable requirements, working conditions and transport impact. A fixed price per defined calibration can make routine costs predictable. For uncertain remedial work, a time-based arrangement with agreed rates, approvals and a ceiling can preserve flexibility. Check incentives for unnecessary repairs or rushed acceptance.

Agree clock boundaries, acceptance, data access, subcontracting, change approval, escalation and exit arrangements. Review failures jointly and coach the provider on recurring documentation gaps. Verify effectiveness on later deliveries. Recheck market changes, support withdrawal, exchange-rate exposure and viable alternatives before renewal.

**A backup takes six weeks to qualify. Existing cover lasts four weeks. What must the sourcing plan address?**

<details><summary>Check your reasoning</summary>

At least two weeks remain exposed even if qualification begins immediately and the backup then delivers without additional delay. Verify capacity and actual lead time, begin advance qualification or arrange temporary covered service. Exercise the transfer with representative records and confirm accepted output.

</details>

**Supplier strategy**

Map impact, time to replace, market capacity and upstream dependencies. Define proportionate specifications and review frequency. Low annual spend can coexist with a long interruption and high consequence.

Le coût d’achat ne mesure pas la dépendance.

IAM Syllabi v2.0 pp. 20, topic 10.01

Segment supply by business impact, scarcity, spend, lead time and substitutability. Establish technical and service requirements, acceptance evidence, competence, supportability, safety and sustainability expectations. Evaluate suppliers before award using transparent criteria and assess financial and continuity exposure. Design contracts with roles, deliverables, measurable SLAs, pricing, warranty, data rights, change control, escalation, audit provisions where relevant and exit arrangements. Monitor outcomes, quality and delivery, not only invoice cost. Manage contract changes and dependencies over time, including second-source qualification and knowledge transfer.

**Example** · A sole-source specialist promises 95% turnaround in ten days. Define the denominator, clock start and stop, permitted exclusions, acceptance criteria and escalation. Verify alternate capacity before assuming a contingency exists.

**Exam trap** · An SLA penalty is not an operational control or guarantee of availability.

#### Commercial incentives and retained control

A time-and-materials agreement can help when scope is uncertain but leaves the buyer exposed to hours used. A fixed price can support a defined deliverable but may encourage exclusions when scope is unclear. Performance-linked payment requires a credible baseline and agreement on causes outside the provider’s control.

Define when the clock starts and stops, who can approve exclusions and what counts as an accepted return. Pair turnaround with evidence quality and recurrence. Include access to records, change control, escalation and tested exit arrangements. The 2024 guidance on external provision extends the discussion to products, technology and services.

A contractor processes 100 jobs. Ninety meet the deadline, 95 pass evidence review and 88 do both. The customer needs both. The combined result is 88%, even though the separate figures look stronger. Link the two records using a stable job identifier.

**How many jobs failed both criteria, and why might paying on speed alone mislead?**

<details><summary>Compare your answer</summary>

The union of timely and documented jobs is 90+95−88 = 97. Three met neither criterion. Two were timely but lacked evidence. A speed-only bonus could reward those two despite an incomplete outcome.

</details>

ISO/TC 251 §8.3 · IAM syllabus 10.01–10.02

**Two suppliers source the same specialist part from one factory. Assess resilience.**

<details><summary>Compare your answer</summary>

Trace critical dependencies beyond tier one. Estimate time to exhaust usable stock against time to restore or qualify another source. At 12 units per week and 60 usable units, cover is five weeks. Alternative supply at week eight leaves a three-week exposure before uncertainty.

</details>

### 10.02 · Quality assurance and supplier development (M10-D02)

#### Find out whether supplier quality improved beyond sorting

*Diploma · IAM Qualifications Syllabi v2.0 · 10.02 · p. 20*

An incoming shipment contains mismatched serial numbers. Record the requirement, affected lots and full population potentially exposed. Control suspect items in the receiving process, trace any units already distributed and establish responsibility for disposition. Correctly relabelling one shipment only demonstrates containment of that shipment.

Follow the supplier’s creation of labels from order entry to packaging. Challenge competing explanations such as shared print queues and a wrong customer file. If concurrent jobs mix labels, agree a controlled correction, a responsible owner and a test that recreates the original conflict. Verify both positive matches and deliberately mismatched test records.

Define a follow-up sample covering later lots, staff and busy periods. Compare defects arriving at receipt with defects escaping to users. Specify additional review or alternative sourcing if performance remains unacceptable. A reduction in customer complaints may result entirely from extra screening at the receiving site.

**Incoming mismatches remain at 8 per 1,000. Escapes fall from 4 per 1,000 to 1 per 1,000 under the same exposure. What can be claimed?**

<details><summary>Check your reasoning</summary>

The observed escape rate fell by (4 − 1)/4 = 75% relative to baseline. Upstream mismatch incidence is unchanged. Check detection methods and uncertainty, then verify the supplier’s process correction before relaxing receiving controls.

</details>

**Supplier quality**

Distinguish sorting an affected lot from changing the process that produced it. Agree a causal test, implementation evidence and follow-up sample across later lots. Monitor escape and rejection rates together.

Un tri corrige un lot sans établir la maîtrise future.

IAM Syllabi v2.0 pp. 20, topic 10.02

Use risk-based assurance across supplier selection, production, delivery and service. Define inspection or acceptance criteria, traceability, competence and evidence before delivery. Evaluate nonconformities according to consequence and contractual requirements; contain affected items and request evidence-based corrective action. Use supplier scorecards with consistent populations, trend analysis and balanced measures. For chronic issues, agree improvement plans with milestones and verification; consider joint process improvement or alternative sourcing. Ensure that independent verification and authorized acceptance remain available for critical outputs. Review effectiveness and update procurement strategy when risk changes.

**Example** · A supplier's on-time rate rises from 80% to 95%, but returned units have more traceability defects. Evaluate quality separately, investigate incentives and require corrective action; do not reward delivery at the expense of conformity.

**Exam trap** · Averages can hide critical individual defects.

**Supplier defects rise from 4 in 200 to 6 in 600. Should you escalate based on counts?**

<details><summary>Compare your answer</summary>

Observed proportions fell from 2% to 1%. Verify inspection consistency, severity and uncertainty. One critical defect can trigger action regardless of trend. Separate immediate containment from process correction and agree how later lots will demonstrate effectiveness.

</details>

### Supplier scorecard

**A critical repair supplier returned 18 of 25 accepted jobs within the contracted 10-day target. Two records lack required traceability. The SLA target is 95% on time. Define the KPI, assess performance, propose response and a sourcing contingency.**

<details><summary>Compare your answer</summary>

On-time rate = 18/25=72%, below target by 23 percentage points. Treat missing traceability separately as a conformity issue; contain affected items and assess risk. Review contractual definitions and exclusions, notify supplier, require root-cause corrective action and verify improvement. Assess alternate qualified capacity, buffer stock, data handover and contractual escalation. Do not allow penalties to replace continuity arrangements.

</details>

## M11 · Demand Forecasting and Capital Expenditure Planning

### 11.01 · Demand forecasting and uncertainty (M11-L01)

#### Translate demand into a capacity decision

A forecast describes plausible demand. A target states what the organisation wants. Installed capacity limits what historical throughput could reveal. Start with fulfilled work, refused requests, backlog change and service changes. Separate trend, seasonal peaks and one-off events.

A workshop completes 80 jobs. Its backlog grows from 15 to 25 and five additional requests are refused before entry. Assuming no cancellations or reclassification, accepted demand is 80 + 25 − 15 = 90 and total expressed demand is 95. Forecast work hours by job type and test high-demand cases against lead times.

*IAM Syllabi v2.0 · 11.01 · p. 21 · Anatomy §7.5.1*

**When would the backlog equation overstate new requests?**

<details><summary>Check your reasoning</summary>

If older work was transferred in from another site or reclassified into scope. Reconcile movements and avoid counting the same request as both refused and accepted.

</details>

Define the service demand to forecast and time horizon. Use historical data, seasonality, trends, utilization, external drivers, technology and stakeholder plans. Compare simple moving averages, trend models and scenarios as appropriate. Validate forecast error and revise as new evidence appears. Distinguish demand from observed usage constrained by capacity.

**Example** · Monthly service requests of 80, 100 and 120 produce a simple three-month moving average of 100; rising trend may require a different model.

**Exam trap** · Historical demand is not automatically future demand, especially after structural change.

### 11.01 · Capacity planning and future scenarios (M11-L02)

Translate demand into required effective capacity, accounting for availability, productive time, peak loads, maintenance windows, redundancy and skills. Evaluate base, high and low scenarios, external trends and emerging technology. Consider non-asset solutions such as scheduling or process improvement before committing capital. Define triggers for expansion.

**Example** · A unit delivers 40 services/day when available; at 80% availability its simplified expected capacity is 32/day, before other constraints.

**Exam trap** · Average expected capacity alone does not guarantee a required service level during peaks.

### 11.02 · CAPEX appraisal and portfolio governance (M11-L03)

#### Separate the investment case from its financing envelope

A capital plan links forecast demand and available capacity to timed investment. Build a demand range, identify service gaps and assess non-capital options such as redeployment or demand management. Distinguish expansion, renewal and compliance needs. Identify enabling works and constraints on labour, approvals, outages and future operating budgets.

Compare incremental cash flows against a consistent baseline. Match real cash flows to real rates and nominal cash flows to nominal rates. Discount year t by dividing by (1 + r) raised to t. NPV measures discounted surplus, payback describes recovery speed and an internal rate of return is a rate at which NPV vanishes. Non-conventional flows can have more than one such rate.

A proposal needs 90k now and 50k next year. Funding limits are 100k and 40k. Combined funding equals combined need but year two is short 10k. Verify whether carry-forward is allowed before approval. Revisit assumptions at design, commitment and commissioning. Compare actual demand, cost and realised benefits with the authorised case.

*IAM Syllabi v2.0 · 11.02 · p. 21*

**Why might a smaller staged option win despite lower central NPV?**

<details><summary>Check your reasoning</summary>

It can satisfy annual limits or preserve the ability to delay expansion until new information arrives. Quantify the cost of waiting and the trigger for expansion, including lead time.

</details>

Identify alternatives and define investment criteria aligned with strategy, service, mandatory obligations, risk and sustainability. Appraise costs, benefits and uncertainty using consistent methods. Prioritize investments within funding and delivery constraints, account for dependencies and review actual benefits. Define decision gates and maintain a transparent investment register.

**Example** · A multi-year fleet programme staggers replacement to align budget, training, delivery and operational readiness.

**Exam trap** · A project ranking based only on NPV may exclude essential compliance projects or ignore resource constraints.

### 11.01 · Forecasting, capacity and uncertainty (M11-D01)

#### Backtest a demand forecast at the actual decision horizon

*Diploma · IAM Qualifications Syllabi v2.0 · 11.01 · p. 21*

A service orders capacity two months ahead. Count eligible requests by month, including unmet demand and removing repeat submissions. Separate peak and routine work. Reconcile requests with completed jobs and waiting lists. Record changes in eligibility or technology that might break historical comparability.

Suppose demand from January through May is 80, 90, 100, 110 and 120 jobs. At the end of February a two-month trailing mean predicts April at (80 + 90)/2 = 85. At the end of March the same rule predicts May at (90 + 100)/2 = 95. Define error as actual minus forecast. Both errors are +25, so mean absolute error is (25 + 25)/2 = 25 jobs. Positive average error warns of underforecasting.

A trend of ten extra jobs per month predicts 90 + 2 × 10 = 110 and 100 + 2 × 10 = 120. It wins these two tests. Two test points offer weak evidence about seasonality. Extend the rolling test, compare the cost of shortages and excess, and inspect unusual periods. A new vendor’s self-service product may remove simple requests and increase average handling time for those remaining.

**If the product removes 20 of 120 jobs but average handling rises from one hour to 1.3 hours, can staffing fall proportionally?**

<details><summary>Check your reasoning</summary>

The previous workload was 120 × 1 = 120 hours. The new one is 100 × 1.3 = 130 hours. At 50 currency units per productive hour the direct workload cost rises from 6,000 to 6,500 before licences and implementation. Test the service deadline against peak staffing and validate vendor claims in a pilot.

</details>

**Demand forecasting**

Move the forecast origin through time. Fit only to information then available and score predictions at the actual decision horizon. Compare a seasonal baseline, bias and cost of shortage. Avoid future data leakage.

Ne donne pas au modèle des informations du futur.

IAM Syllabi v2.0 pp. 21, topic 11.01

Define the demand variable, horizon, segmentation and units. Review historical actual demand, seasonality, trends, structural shifts and external drivers. Observed usage can be censored by capacity constraints, so include unmet demand and stakeholder plans. Compare simple forecasts such as moving average and trend with scenario-based judgement; validate on held-out periods and measure errors such as MAE, bias and where appropriate MAPE (problematic at zero demand). Translate forecast into effective capacity considering availability, skill, downtime, peak demand and service level. Set expansion triggers and review frequency rather than assuming a single forecast is certain.

**Example** · Actual demand over three months is 100, 120 and 140. A three-period mean forecasts 120, but the upward trend suggests it may lag. Compare a trend model and validate on later periods before using it for capital decisions.

**Exam trap** · A precise forecast number is not a guarantee; avoid false precision and account for peaks.

#### Forecasting installed-base workload

Forecast service demand separately from the workload generated by installed assets. A fleet can shrink while maintenance hours grow if remaining units age or work harder. Segment by duty, support status and cohort before applying historical averages.

A base of 80 young units requires 2 planned hours each and 20 older units require 5 each. Total work is 80×2+20×5 = 260 hours. Next year 60 young and 35 older units require 120+175 = 295 hours. Five fewer assets still generate 35 more planned hours.

Add expected unplanned work separately using exposure and failure scenarios. Compare against productive hours by competence and shift. Back-test the method at the procurement horizon and stress-test a technology transition that invalidates historical rates.

**What would a simple count-based estimate predict using the historic fleet average of 2.6 hours?**

<details><summary>Compare your answer</summary>

For 95 units the estimate is 247 hours. It understates the segmented forecast by 48 hours because the age mix shifted. The segmented result itself still depends on the validity of the cohort rates.

</details>

IAM syllabus 11.01–11.02

**Actual monthly demand is 100, 120, 80. Forecasts are 90, 100, 110. Assess bias and error.**

<details><summary>Compare your answer</summary>

Define error as actual minus forecast. Errors are 10, 20 and −30. Mean error is zero but mean absolute error is 20. A forecast can be unbiased on average and still miss peaks badly. Back-test on rolling holdout periods and compare a simple baseline at the required lead time.

</details>

### 11.02 · CAPEX planning and investment governance (M11-D02)

#### Price the option to wait

*Diploma · IAM Qualifications Syllabi v2.0 · 11.02 · p. 21*

A depot can expand now or pay for a study and decide later. Establish mandatory continuity and environmental conditions first. Screen shift changes, shared capacity, staged purchases and expansion against these conditions. Ask users about service access, assess local disruption and verify staff, power and funding dependencies. The following comparison assumes both shortlisted approaches pass.

Use incremental present values in thousands relative to continuing the existing service. Immediate expansion gives +80 if demand is high and −40 otherwise. A scenario assessment assigns high demand probability 0.6. Expected net benefit is 0.6 × 80 + 0.4 × (−40) = 32. Assume an ideal study reveals demand before commitment. Delayed expansion gives +60 in the high state after delay costs. In the low state, cancellation gives zero. The study costs 5 in either case.

Work backwards. At the later decision choose expansion only in the high state. Waiting gives 0.6 × 60 + 0.4 × 0 − 5 = 31. Immediate investment leads by 1. Test probability, study accuracy and delivery risk before recommending a narrow winner. Record funding year, change triggers and the benefit owner. Compare actual service, constraints, costs and outcomes with the approved investment plan after delivery.

**At what high-demand probability p do the two choices tie under those assumptions?**

<details><summary>Check your reasoning</summary>

Immediate value is 80p − 40(1 − p) = 120p − 40. Waiting gives 60p − 5. Equality requires 60p = 35, hence p = 35/60 ≈ 58.33%. Below that threshold waiting beats immediate investment, but compare doing nothing too if feasible. An imperfect study requires a revised decision tree.

</details>

**Capital appraisal**

Work backwards from terminal cash flows. At chance nodes use justified probabilities, at decision nodes choose the best feasible branch given information then available. Discount dates consistently and include the cost of delay.

Au nœud de décision on choisit, au nœud aléatoire on pondère.

IAM Syllabi v2.0 pp. 21, topic 11.02

Develop capital proposals from forecast service gaps, condition, obsolescence, risk and strategy. Compare non-asset options, phased expansion, renewal and new capacity. Apply feasibility constraints, lifecycle economics, risk and sustainability, and identify funding and delivery dependencies. Build a multi-year investment register with timing, costs, contingency, approvals and benefit ownership. Evaluate deferral and real flexibility where uncertainty is high, such as a staged expansion with triggers. Review at decision gates when costs or demand change. Compare actual spending, service and benefits to the approved case after delivery.

**Example** · A base forecast needs two units, high scenario needs three. If lead time permits, procure two with an approved trigger for the third; if the lead time exceeds service tolerance, consider reserving capacity or another risk treatment.

**Exam trap** · CAPEX approval does not prove demand or benefits will materialize.

**An irreversible expansion is attractive only in a high-demand scenario. How do you value a staged option?**

<details><summary>Compare your answer</summary>

Draw the decision before uncertainty and a second decision after learning. Suppose immediate net values are +100 or −60 with equal probabilities. Expected value is 20. A study costing 10 now that perfectly reveals demand lets you take only the positive branch, giving 40 at zero discount. Real studies are imperfect and delays can destroy benefits.

</details>

### Demand and capital capacity

**Forecast service demand at 1,200 jobs/year, high case 1,500. Each station can complete 700 jobs/year when available, with assumed effective availability 90%. Estimate minimum stations for each scenario and identify why the answer is not sufficient for procurement.**

<details><summary>Compare your answer</summary>

Expected effective capacity = 700 × 0.90 = 630 jobs/station/year. Base ceil(1,200/630)=2 stations; high ceil(1,500/630)=3. These are simplified averages, not guaranteed service. Assess peak loads, skills, shared failures, maintenance windows, service targets, queues, lead times and continuity. Compare process improvement, sharing and staged CAPEX; validate forecast and set trigger points. Review post-investment actual demand and benefits.

</details>

## M12 · Methods for Realising Whole Life Value from Assets

### 12.01 · Whole-life value and decision criteria (M12-L01)

#### Make a whole-life recommendation that survives challenge

Start with the service objective, decision owner, time horizon and counterfactual. Exclude unacceptable options before weighting preferences. Use cost comparison for equivalent service, cost-effectiveness for a common measurable outcome and multi-criteria analysis when important consequences resist monetary valuation.

Define each criterion, direction, unit and anchored scale. Agree weights for the value of moving from the worst anchor to the best. This is swing weighting. A weighted sum permits compensation and assumes defensible trade-offs across criteria. It cannot protect a hard safety floor. Avoid correlated criteria representing the same outcome twice.

Option A scores 90 on readiness and 40 on affordability. B scores 70 and 80. With readiness weight w, A = 40 + 50w and B = 80 − 10w. Equality needs 60w = 40, so w = 2/3. At 60% A earns 70 and B 74. At 80% A earns 80 and B 72. Present the switching point, range of credible weights and evidence that might change the recommendation.

*IAM Syllabi v2.0 · 12.01 · p. 22*

**If only A meets the minimum service requirement, should B win at 60%?**

<details><summary>Check your reasoning</summary>

No. Exclude B or develop a feasible modified option and score its additional costs and effects. Recheck A against affordability and every other constraint before approval.

</details>

Whole-life value combines financial and nonfinancial outcomes over the period an asset contributes to organizational objectives. Define stakeholder value and decision criteria; identify feasible options; compare costs, risk, service and sustainability across the lifecycle. Use multi-criteria decision analysis when meaningful, with transparent weights and sensitivity. Hard constraints remain pass/fail, not tradeable points.

**Example** · A fleet replacement is evaluated for availability, safety, maintainability, emissions, cost and training burden.

**Exam trap** · Weighted scores can hide unacceptable constraints; screen mandatory requirements first.

### 12.02 · Discounted whole-life costing and equivalent annual cost (M12-L02)

#### Compare options with unequal economic lives

Equivalent annual cost converts a present cost into a constant series of end-of-year payments. It supports comparisons under comparable service and repeatability assumptions. If demand ends on a known date or technology changes materially, model a common horizon and explicit residual values instead.

At 10%, the two-year annuity factor is 1/1.1 + 1/1.1² = 1.73554. A total present cost of 210 therefore gives annual cost 210/1.73554 ≈ 121. A one-year service contract costing 115 at each year end is cheaper if it can be renewed on identical terms with equivalent service. Recheck renewal exposure and exclusions.

*IAM Syllabi v2.0 · 12.02 · p. 22 · Anatomy §§7.5.9–10*

**What if the second contract year rises to 140?**

<details><summary>Check your reasoning</summary>

Present cost = 115/1.1 + 140/1.21 ≈ 220.25. The two-year option at 210 now costs less on that horizon. Comparing the first annual payment alone would mislead.

</details>

For cost-only comparisons use present value of acquisition plus discounted future net costs less discounted residual value. For different lifetimes, compare equivalent annual cost (EAC) where repeating service and assumptions justify it: EAC = PV cost × r/[1−(1+r)^−n]. At zero discount, divide cost by years. Include all relevant activity costs and consistent timing; use real/nominal assumptions consistently.

**Example** · A 10,000 purchase and 1,000 cost at the end of year one discounted at 5% has PV cost 10,952.38.

**Exam trap** · A lower PV cost over a shorter life does not necessarily mean lower annual service cost.

### 12.02 · Unit costs, model validation and uncertainty (M12-L03)

Use activity quantities and validated unit costs for labour, materials, energy, outsourced services and other drivers. Distinguish fixed, variable and incremental costs; avoid double counting overhead. Verify model inputs against actual data, record sources, test sensitivities and scenarios, and update estimates when scope or prices change. Compare outcomes after decisions and use lessons to improve future models.

**Example** · A maintenance task takes 2.5 hours at 80 per hour plus 60 in parts, giving 260 direct cost before other relevant costs.

**Exam trap** · A precise spreadsheet does not make uncertain inputs accurate.

### 12.01 · Whole-life value, decision analysis and constraints (M12-D01)

#### Show whose value changes the decision

*Diploma · IAM Qualifications Syllabi v2.0 · 12.01 · p. 22*

A public service compares a central depot with a distributed network. Leadership wants affordable continuity. Remote users value access, staff value manageable journeys and communities value reduced emissions. Document how consultation changes the criteria. Check mandatory coverage, risk limits and resource constraints first. Consider build impacts, operating journeys, maintenance, future adaptation, renewal and disposal on the same horizon.

For illustration, translate each criterion to a scale from 0 to 100 with agreed worst and best anchors. Higher is better. Central scores 90 for whole-life affordability, 50 for access and 80 for environmental performance. Distributed scores 60, 90 and 70. Stakeholders assign weights 0.5, 0.3 and 0.2 to the respective full improvements. This additive model assumes the trade-offs are acceptable and the criteria do not count the same benefit twice.

Central scores 0.5 × 90 + 0.3 × 50 + 0.2 × 80 = 76. Distributed scores 0.5 × 60 + 0.3 × 90 + 0.2 × 70 = 71. A score of 76 is a preference under those assumptions. It is neither a financial return nor evidence that a facility delivers 76% of its potential. Record disputed impacts and monitor actual journeys, service and cost over time.

**Access becomes more important. Move 0.1 of weight from affordability to access. Does the preference change?**

<details><summary>Check your reasoning</summary>

Central now scores 0.4 × 90 + 0.4 × 50 + 0.2 × 80 = 72. Distributed scores 0.4 × 60 + 0.4 × 90 + 0.2 × 70 = 74. The ranking reverses. Explain the contested trade-off to the decision authority and verify whether minimum access belongs among the mandatory constraints.

</details>

**Whole-life value**

Define criteria that do not double count, anchor worst and best performance, and agree the value of moving between those anchors. Assess sensitivity and check that compensation between criteria is acceptable.

Donne un sens aux échelles avant de pondérer.

IAM Syllabi v2.0 pp. 22, topic 12.01

Define value from organizational objectives and stakeholder outcomes. Compare feasible alternatives using a common service boundary, horizon and assumptions; include costs, service, risk, sustainability and capability. Where monetization is credible, use incremental discounted flows; otherwise retain explicit nonfinancial criteria. Multi-criteria decision analysis requires transparent scales, weights and sensitivity analysis. Remove mandatory noncompliance before scoring; do not let cheap cost compensate for unacceptable risk. Account for interactions and avoid double counting correlated benefits. Record rationale, residual uncertainty, approvals and review triggers. Reassess after implementation to learn from realized outcomes.

**Example** · A scoring model gives cost 40%, service 35% and sustainability 25%. A candidate fails a mandatory acceptance test. Exclude it from scoring unless the requirement is legitimately resolved, regardless of its total points.

**Exam trap** · Weighted scores are decision aids, not objective measurements of value.

**A scores 80 for service and 40 for sustainability. B scores 60 and 90 respectively. Find the switching weight for service.**

<details><summary>Compare your answer</summary>

For service weight w, A scores 40 + 40w and B scores 90 − 30w. Equality occurs at 50/70 ≈ 71.4%. Above this A leads. This assumes comparable value scales and additive preferences. Keep non-negotiable constraints outside the weighted sum and document who owns the weights.

</details>

### 12.02 · Discounted whole-life cost, EAC and model assurance (M12-D02)

#### Model a cost shock that changes several assumptions together

*Diploma · IAM Qualifications Syllabi v2.0 · 12.02, p. 22 · extension to the two-year overhaul example*

A support withdrawal can raise future servicing costs and remove the market for the equipment at the same time. A sensitivity check changing one input while fixing all others can miss the combined exposure. At the original investment date, compare two mutually exclusive, illustrative scenarios. Keep the two-year horizon and 5% real rate. Use constant purchasing power and year-end payments.

Under continued support, initial purchase and commissioning cost 10,500. Annual operation and service cost 2,500. Removal is 400 and the sale returns 900 at the end of year two. Present cost is 10,500 + 2,500 ÷ 1.05 + (2,500 + 400 − 900) ÷ 1.05² = 14,695.01. Under withdrawal before year one, annual cost becomes 2,800 and no sale proceeds are available. Present cost is 10,500 + 2,800 ÷ 1.05 + (2,800 + 400) ÷ 1.05² = 16,069.16.

If the withdrawal probability is assumed to be 20%, expected present cost is 0.80 × 14,695.01 + 0.20 × 16,069.16 ≈ 14,969.84. The adverse scenario still needs funding if it happens. Ask where the probability came from, what evidence would change it and whether continued use remains feasible after withdrawal. Avoid adding another allowance for the same modelled losses. La moyenne pondérée ne finance pas le scénario défavorable.

**Another feasible option has a certain present cost of 15,000 and equivalent service. Which probability would reverse the expected-cost ranking?**

<details><summary>Check your reasoning</summary>

Let p be the probability of withdrawal. Set 14,695.01 + p × (16,069.16 − 14,695.01) equal to 15,000. The gap of 304.99 divided by the increase of 1,374.15 gives approximately 22.2%. Above that threshold, the certain option has lower expected cost. Separate this calculation from a decision about tolerable exposure, funding or continuity.

</details>

#### Reconcile an overhaul estimate and revise whole-life cost

*Diploma · IAM Qualifications Syllabi v2.0 · 12.02 · p. 22*

Create an activity breakdown with date, quantity, unit, source and uncertainty. Reconcile technician time to approved work orders and material issues to returns and invoices. Check whether labour rates already include overhead. Ask supervisors why abnormal hours occurred before extrapolating them. Specify the basis for asset value, distinguishing an accounting balance from a recoverable disposal receipt.

A two-year service option costs 10,000 to acquire and 500 to commission now. Each year operation costs 1,000 plus ten services. Each service needs two hours at 60 and parts at 30, or 2 × 60 + 30 = 150. Annual expenditure is 1,000 + 10 × 150 = 2,500. Removal costs 400 at the end of year two and a buyer pays 900 then. All amounts use constant purchasing power with an illustrative real rate of 5%.

Present cost is 10,500 + 2,500/1.05 + (2,500 + 400 − 900)/1.05² = 10,500 + 2,380.95 + 1,814.06 = 14,695.01. Keep unrounded amounts until the end. At year one, actual service cost is 180 per job. Check volume, work mix, price and efficiency separately. Keep the approved baseline and record actuals alongside the latest forecast.

**If the higher unit cost persists in year two, how far does the revised total move on the original valuation date?**

<details><summary>Check your reasoning</summary>

Each year adds 10 × (180 − 150) = 300. The present increase is 300/1.05 + 300/1.05² ≈ 557.82. Using unrounded components gives 15,252.83 total. At the year-one decision date only future differences matter. Test a lost disposal receipt and correlated cost increases separately. Assign a reviewer to refresh the rates and record when a one-off event should be excluded.

</details>

**Cost model revision**

Freeze actual quantities and rates to date. Re-estimate remaining work from comparable evidence, including changes in risk, prices and scope. Reconcile to the original baseline and keep a separate forward-looking model for new choices.

Conserve les dépenses passées et revois le reste à faire.

IAM Syllabi v2.0 pp. 22, topic 12.02

Define base date, common service, cost breakdown, timing, discount rate and residual assumptions. Calculate present cost as initial cost plus discounted future net costs, subtracting receipts. For equivalent repeatable service alternatives with different lives, equivalent annual cost is PV cost × r/[1−(1+r)^−n]; at zero rate divide by years. If repeatability or service equivalence is invalid, use a common horizon and explicit replacement or residual assumptions instead. Construct activity estimates from quantities and verified unit costs, distinguish incremental and allocated cost, and avoid double counting overhead. Perform sensitivity, break-even and scenario analysis, document evidence and compare actual costs against the model.

**Example** · A repeatable option has PV cost 50,000, five-year life and rate 5%; EAC ≈ 11,549/year. Compare to alternatives only if equivalent service and assumptions justify annualization.

**Exam trap** · EAC is not simply PV divided by years unless discount rate is zero.

#### Cost modelling when replacement lives differ

Option A costs 60 now and lasts two years. B costs 85 and lasts three. Assume identical service, zero salvage at end of life, unchanged real replacement prices, zero operating cost difference and 5% real discounting. Use six years so both end with complete cycles.

A is purchased at years 0, 2 and 4. Present cost is 60 + 60/1.05² + 60/1.05⁴ ≈ 163.78. B is purchased at years 0 and 3. Its present cost is 85 + 85/1.05³ ≈ 158.43. Buying again at year six would pay for service outside the horizon.

Equivalent annual cost converts a present cost into equal year-end payments. For rate r and life n, divide the cycle cost by the sum of (1+r)^(−t) from t = 1 to n. A gives 60/1.85941 ≈ 32.27. B gives 85/2.72325 ≈ 31.21. Both comparisons favour B under these assumptions.

**How would a firm closing after two years change this answer?**

<details><summary>Compare your answer</summary>

Both alternatives must deliver only two years. Estimate B’s net sale proceeds at year two. Its premium is 25 now. Break-even proceeds equal 25×1.05² = 27.56 rounded. Repeatability is no longer the decision premise.

</details>

IAM syllabus 12.01–12.02

**Asset A costs 120 in present terms over three years. B costs 180 over five. Compare repeatable equivalent service at 5%.**

<details><summary>Compare your answer</summary>

Divide each present cost by its annuity factor. A gives 44.07 annually using the unrounded three-year annuity factor and B gives 180/4.32948 = 41.58. B has lower annual cost. Verify that repeating cycles remains realistic. If a programme ends after three years, explicitly value B’s remaining service or sale proceeds instead.

</details>

### Equivalent annual cost and uncertainty

**Compare two repeatable equivalent-service options at 5%. A has present value cost CHF 60,000 over five years. B has PV cost CHF 80,000 over eight years. Calculate EAC and explain when the comparison is valid.**

<details><summary>Compare your answer</summary>

EAC = PV × r/[1−(1+r)^−n]. A ≈ 60,000 × 0.230975 = CHF 13,858/year. B ≈ 80,000 × 0.154722 = CHF 12,378/year. B is cheaper per equivalent year on these assumptions. Validity depends on comparable service, repeatability or appropriate horizon adjustment, discount rate, future costs and residual assumptions. Test sensitivity and consider nonfinancial risk, sustainability, compliance and obsolescence. Review costs after implementation.

</details>

## Glossary

**Asset** · An item, thing or entity that has actual or potential value to an organization.

**Asset management** · Coordinated activities for realizing value from assets.

**Asset management system** · Interrelated organizational arrangements governing asset management; broader than software.

**Line of sight** · Traceable connection between organizational goals and asset decisions, plans and work.

**SAMP** · Strategic asset management plan: explains translation of organizational objectives into asset objectives and approach.

**AMP** · Asset management plan: specifies actions, timing, resources, responsibilities and measures.

**CAPEX** · Expenditure on acquisition or improvement meeting applicable capitalization criteria.

**OPEX** · Operating expenditure under applicable accounting policies.

**NPV** · Net present value: discounted net cash flows including initial investment.

**IRR** · Discount rate at which NPV equals zero.

**EAC** · Equivalent annual cost: annualized present-value cost for a defined life and discount rate.

**Sunk cost** · Past cost that cannot be recovered.

**Opportunity cost** · Value of the best alternative foregone.

**Residual value** · Estimated net value recovered at the end of the defined period.

**Criticality** · Importance of an asset or function based on consequences of its loss in context.

**Residual risk** · Risk remaining after treatment.

**FMEA** · Failure modes and effects analysis: structured examination of how functions fail and their effects.

**RCM** · Reliability-centred maintenance: structured determination of suitable failure management policies.

**RTO** · Target recovery time for a disrupted service.

**RPO** · Acceptable data loss expressed as a point in time.

**MTBF** · Mean operating time between failures for a repairable item, defined for a population or system.

**MTTR** · Mean time to repair or restore under a stated definition.

**Availability** · Ability or proportion of time to be ready to perform required function under stated conditions.

**Reliability** · Ability to perform a required function under stated conditions for a specified period.

**Maintainability** · Ability to be restored under defined conditions and resources.

**CMMS** · Computerized maintenance management system.

**EAM** · Enterprise asset management; also used for software supporting enterprise asset lifecycle processes.

**ERP** · Enterprise resource planning system integrating enterprise processes and resources.

**Data steward** · Role maintaining data standards, quality and governance practices.

**Master data** · Core reference data shared by business processes and systems.

**UAT** · User acceptance testing against agreed requirements and scenarios.

**SLA** · Service-level agreement with defined measurable commitments.

**RACI** · Responsible, Accountable, Consulted, Informed responsibility matrix.

**DMAIC** · Define, Measure, Analyze, Improve, Control improvement method.

**PDCA** · Plan, Do, Check, Act iterative improvement cycle.

**KPI** · Key performance indicator linked to a defined objective.

**Leading indicator** · Measure of a driver or control that precedes an outcome.

**Lagging indicator** · Measure of an outcome already realized.

**Whole-life costing** · Assessment of relevant costs over a defined asset/service life.

**Whole-life value** · Financial and nonfinancial outcomes over the lifecycle, aligned with objectives.

**Sensitivity analysis** · Test of how results change when assumptions vary.

**Scenario analysis** · Comparison of coherent sets of uncertain assumptions.

**Asset hierarchy** · Structured relationships between assets, systems and components.

**Functional location** · Position or function where an asset is installed or used.

**Data lineage** · Traceable origin and transformations of data.

**Idempotency** · Property of an operation where repeating it does not duplicate its intended effect.

**Business case** · Evidence-based justification of a proposed decision, options, impacts and delivery.

**Benefits realization** · Planning, measuring and verifying actual outcomes against a baseline.

**Audit criteria** · Requirements or reference against which audit evidence is assessed.

**Corrective action** · Action addressing causes of a nonconformity to prevent recurrence.

**Service target and task rationale** · Start at the required service, identify the asset function and trace the failure consequence to a specific funded task. A chain breaks when a team cannot explain what a missed task would change.

**Declared boundaries and interfaces** · Scope sets services, locations, responsibilities and interactions. Legal title tells you little about dependence on a leased service. Record who controls each boundary and how performance crosses it.

**Incremental discounted cash flows** · Compare the future differences between options against one reference case. Record dates and signs before discounting. Show released staff capacity separately if the staffing bill stays unchanged.

**Time-phased resource loading** · Translate task quantities into hours by skill and date. Compare the resulting load to usable hours after absences, access windows and competing commitments. A total headcount hides shift conflicts.

**Contractual acceptance criteria** · Define the required outcome, documentary evidence, witness arrangements and authority for exceptions. A performance incentive can change behaviour without changing what the customer has a right to receive.

**Readiness and handover decision** · Separate purchase, physical delivery, technical acceptance and transfer of responsibility. The gate record ties evidence to a named accepting authority and states the treatment of open conditions.

**Risk evaluation and delegated limits** · Estimate exposure with verified controls in place. Compare it with decision limits and record any escalation. A financial model of average loss cannot determine who is empowered to accept the tail risk.

**Decision-specific data requirements** · Identify the decision, decision maker and latest useful instant. Work backwards through collection, verification and distribution. Test a withdrawal just after the source refresh to expose the maximum lag.

**Stakeholder and obligations register** · Identify affected parties, evidence of each requirement, decision rights and change triggers. Include communities with low formal power. A preference can shape an option without displacing an obligation.

**Scenario review of policy alternatives** · Apply the same difficult case to both drafts. Ask local and corporate decision makers to explain who acts, which evidence matters and who can authorise a departure. Compare the answers and resolve contradictions.

**Strategic asset management plan** · Translate organisational objectives into asset management objectives and explain the approach to achieving them. Test strategic alternatives against demand, constraints and uncertainty. This sits above individual work packages.

**Integrated multi-year programme** · Phase capital cash needs, recurring costs, resource demand and expected benefits together. Test the effect of delaying one programme on later work and risk. Financing and competent labour are separate constraints.

**Communicated asset-group plan** · Issue work packages, resource estimates, milestones and outcome measures to the people responsible. Trace one package back to strategy and ask the recipient to explain the escalation route.

**Feasibility gate** · Test all hard constraints before assigning preference scores. An option failing a binding condition cannot regain feasibility by winning points elsewhere. Record what evidence would permit reconsideration.

**Outcome-based requirement** · Define a measurable service output and test environment. Include representative loads, errors and degraded conditions. A brand name can prematurely exclude a solution that would meet the need.

**Packaging and market assessment** · Compare supplier capacity, competition, interface risk and retained expertise. Bundling can reduce coordination effort while increasing lock-in. Test who holds acceptance information if the main contractor exits.

**Location of protective inventory** · Compare restoration tolerance with replenishment lead time and its variation. Pooling lowers aggregate stock when demands diversify. Local stock reduces transfer delay. Verify compatibility, shelf life and simultaneous demands.

**Combined peak and fallback capacity** · Align time stamps before summing demand. Model simultaneous peaks, transfer time and loss of the remaining facility. A mean utilisation below full load does not establish a safe opportunity to consolidate.

**Work readiness check** · Planning defines method, resources and prerequisites. Scheduling commits a feasible time and team. Test readiness before commitment and retain a separate record of emergency changes after the freeze.

**Verified unit cost by work type** · Separate task quantity, labour time, rate, material and access. Compare predicted and actual work of equivalent scope. Keep unusual jobs visible and update the estimate with a version and reason.

**Representative functional test results** · Define success under the conditions of demand, including shared dependencies. A start signal confirms activation only. Compare performance evidence to the intended control and revise the risk estimate where justified.

**End-to-end recovery exercise** · Start the clock at disruption. Include detection, authorisation, mobilisation, transfer and verification. Capture bottlenecks and retest actions. Separate restoration of a component from restoration of service.

**Stewardship report** · Combine trends, uncertainty, control effectiveness and decisions required. Name the accountable owner and due date for each material exception. An audit sample informs this report but does not replace management accountability.

**Condition and demand scenarios** · Model future demand and usable condition together. Distinguish deterioration from obsolescence. Overlay lead times, price changes and future service requirements to identify when capability first becomes inadequate.

**Net present value** · Net present value discounts incremental cash flows and subtracts the initial outlay. Compare alternatives on consistent service boundaries. For mutually exclusive choices, examine incremental value and constraints, not just percentage return.

**Flexible budget at actual volume** · Recalculate budget cost for actual output, keeping fixed costs fixed within the relevant range. Compare this with actual cost for a like-for-like variance. Then investigate mix, rates and productivity.

**Investment business case** · State the decision sought and credible reference option, including consequences of deferral. Explain who funds and owns delivery, who verifies benefits and when leadership should reconsider. Include a realistic do-minimum option.

**Common-horizon terminal value analysis** · Rebuild the short scenario with sale proceeds, exit cost and stranded commitments. Compare to the long scenario using equivalent service. Repeating an asset cycle after site closure would assume a service nobody needs.

**Shared dependencies** · Independence is a claim about conditional behaviour. Trace power, staff, access and upstream suppliers. Model the shared event once and calculate the remaining branches conditionally to avoid double counting.

**Reconcile incentives and authority** · Quantify what reserve the response target needs. Present the conflict to the owner of the objectives. Agree a compatible utilisation measure and review actual mobilisation, including what happens during maintenance.

**Expenditure actually displaced** · Identify which payment ceases, its timing and its evidence. Released effort may serve additional demand without reducing the wage bill. Record that capacity outcome separately and avoid charging it twice.

**Compare feasible project combinations** · Build combinations subject to funding, outage, mandatory work and dependencies. Compute aggregate incremental value after interaction effects. A ratio ranking can leave resources unused or omit enabling projects.

**Observe transactions across shifts** · Follow real exceptions and compare task design, permissions, available time and incentives. Ask users to demonstrate the missing decision path. Test the change with the people who face the constraint.

**Sensitivity to value judgements** · Show the crossover and the parties affected. Ask whether community impact is a tradable preference or a constraint. Document the selected weights and uncertainty rather than treating a weighted score as objective fact.

**Controlled comparison of changes** · Seek comparable configurations that differ in one intervention or a planned factorial comparison where appropriate. Preserve exposure and reporting quality. A bundled rollout estimates the combined association only.

**Compare stable relationship keys** · Join old and new work orders on persistent identifiers. Compare linked asset, status and due date. Review authorised remappings and reject unresolved critical links before treating the migration as accepted.

**Witnessed data transfer to a successor** · Confirm rights, file formats, configuration, tooling and the ability to execute a representative job. An exit clause establishes an entitlement. A timed rehearsal reveals whether the service can actually be recovered.

**Named business data owner** · Assign accountability to a business role with authority over use, funding and exceptions. A steward maintains definitions and resolves issues. IT can host and protect the record without owning its business meaning.

**Anchored grading criteria** · Define each ordinal grade with observable evidence, examples and rules for missing information. Run independent ratings on common cases. Do not assume equal distances between categories when aggregating results.

**Idempotent transaction handling** · Give each business event a stable key. The receiver records the committed result and recognises a replay. Test loss of acknowledgement as well as duplicate delivery. Two legitimate issues must have separate keys.

**Definition and data lineage** · Trace records from observation through code mapping, extract and aggregation. Compare a sample under both rule sets and mark discontinuities in the trend. Reconcile exceptions with those who recorded them.

**Impact per equivalent delivered service** · Define the functional unit, service quality, boundary and number of successful reuses. Include social and operational consequences and also show absolute totals. Lower intensity can accompany higher total burden.

**Detection plus response versus warning time** · Compare credible warning intervals with detection lag, diagnosis, access, supply and action time. Use the distribution and shortest credible window. A technically detectable failure mode can still leave no practical opportunity to intervene.

**Effective throughput at each constraint** · Estimate sustainable throughput after downtime, mix and staffing. Locate the bottleneck and inspect downstream blocking. Spare capacity at another step cannot compensate unless work can actually move there.

**Disposition and close-out trail** · Reconcile physical identity, custody transfer, approved destination, outstanding liabilities, residual data and ledger changes. Verify completion against the retirement plan. Removing the EAM record first can destroy the audit trail.

**Failures per unit of exposure** · Agree a failure definition, time at risk, observation period and exclusions. Compare similar duty and age strata and show uncertainty for small counts. A rate still cannot identify the cause of divergence.

**Exposed units by batch and duty** · Ascertain both failed and nonfailed units, exposure and changes in detection. Compare rates by batch under comparable use. Preserve component evidence and test the proposed physical mechanism before changing the design.

**Independent follow-up sampling** · Select later work across shifts after the new control has operated. Trace versions, observe use and compare recurrence by opportunity. A single corrected file demonstrates correction rather than durable prevention.

**Observed performance against task criteria** · Define task conditions and standards, identify gaps and arrange practice with supervision where required. Observe both routine and exception handling. Training attendance records exposure to content, not successful execution.

**Applicability and controls register** · Verify jurisdiction, applicability, effective date and authorised interpretation. Translate each obligation into controls and sample performance. Record ethical concerns and social impacts separately where they exceed legal minima.

**Decision rights and handoffs** · Map current and future accountabilities at the point where work crosses teams. Test a conflict, an absence and an urgent change. Align system permissions to real delegations and review unresolved handoffs after rollout.

**Responses to actual disclosures** · Follow reported concerns through management decisions and feedback. Interview people who did not report, compare incentives and observe whether corrective action followed. Stated values can diverge from rewarded behaviour.

**Service criticality and substitutability** · Map impact, time to replace, market capacity and upstream dependencies. Define proportionate specifications and review frequency. Low annual spend can coexist with a long interruption and high consequence.

**Subsequent lots after verified corrective action** · Distinguish sorting an affected lot from changing the process that produced it. Agree a causal test, implementation evidence and follow-up sample across later lots. Monitor escape and rejection rates together.

**Rolling-origin backtest** · Move the forecast origin through time. Fit only to information then available and score predictions at the actual decision horizon. Compare a seasonal baseline, bias and cost of shortage. Avoid future data leakage.

**Decision tree with conditional choices** · Work backwards from terminal cash flows. At chance nodes use justified probabilities, at decision nodes choose the best feasible branch given information then available. Discount dates consistently and include the cost of delay.

**Multi-criteria value model** · Define criteria that do not double count, anchor worst and best performance, and agree the value of moving between those anchors. Assess sensitivity and check that compensation between criteria is acceptable.

**Actuals plus reforecast to complete** · Freeze actual quantities and rates to date. Re-estimate remaining work from comparable evidence, including changes in risk, prices and scope. Reconcile to the original baseline and keep a separate forward-looking model for new choices.

## References

- [IAM — self-study syllabi and reading list](https://theiam.org/self-study-syllabi/)
- [IAM Certificate — exam specification](https://theiam.org/professional-development/qualifications/iam-certificate/)
- [IAM Diploma — exam specification](https://theiam.org/professional-development/qualifications/iam-diploma/)
- [IAM — detailed qualification syllabus v2.0](https://theiam.org/media/1387/iam-qualifications-syllabi-ver-20.pdf)
- [IAM Anatomy of Asset Management, v4 (2024)](https://theiam.org/knowledge-library/asset-management-an-anatomy/)
- [GFMAM Asset Management Landscape, v3 (2024)](https://gfmam.org/publications/asset-management-landscape-v30)
- [ISO 55000:2024 — overview, principles and vocabulary](https://www.iso.org/standard/83053.html)
- [ISO 55001:2024 — asset management system requirements](https://www.iso.org/standard/55001)
- [ISO/TC 251 — overview of ISO 55001 changes](https://committee.iso.org/sites/tc251/home/projects/published/iso-55001.html)
- [IAM subject-specific guidance](https://theiam.org/knowledge-library/subject-specific-guidelines-ssg/)
- [IAM · The Pathway to Excellence in Asset Management v3.0](https://theiam.org/knowledge-library/the-pathway-to-excellence-in-asset-management-version-30/)
- [IAM · Competences Framework (2014 overview)](https://theiam.org/knowledge-library/competences-framework/)
- [ISO/TC 251 · ISO 55001:2024 changes, French overview p. 2](https://committee.iso.org/files/live/sites/tc251/files/guidance/ISO%20TC251%20ISO55001%20FR.pdf)


## Anatomy and GFMAM reading guide

- Anatomy §7.2.1 · GFMAM §1.1 · Purpose and context → M2-L01
- Anatomy §7.2.2 · GFMAM §1.2 · Stakeholder needs → M2-L01, M2-L05
- Anatomy §7.5.10 · GFMAM §1.3 · Cost and valuation → M5-L01, M3-L07, M12-L02
- Anatomy §7.3.2 · GFMAM §2.1 · Policy → M2-L02
- Anatomy §7.3.3 · GFMAM §2.2 · Management system → M1-L02, M2-L03
- Anatomy §7.3.4 · GFMAM §2.3 · Audit and assurance → M4-L05
- Anatomy §7.3.5 · GFMAM §2.4 · Standards and obligations → M8-L10, M4-L05
- Anatomy §7.10.3 · GFMAM §2.5 · Control of changes → M6-L06, M7-L02, M9-L01
- Anatomy §7.9.1 · GFMAM §2.6 · Risk → M4-L01, M6-L02
- Anatomy §7.5.3 · GFMAM §3.1 · Strategy and objectives → M2-L03
- Anatomy §7.5.1 · GFMAM §3.2 · Demand → M11-L01, M8-L04
- Anatomy §7.5.2 · GFMAM §3.3 · Sustainability → M8-L01, M6-L07
- Anatomy §7.5.4 · GFMAM §3.4 · Planning → M2-L04, M2-L05
- Anatomy §7.6.1 · GFMAM §3.5 · Decisions → M3-L01, M12-L01
- Anatomy §7.5.9 · GFMAM §3.6 · Life cycle value → M12-L01, M6-L07, M3-L07
- Anatomy §7.5.7 · GFMAM §3.7 · Resources → M8-L09, M1-L05
- Anatomy §7.5.5 · GFMAM §3.8 · Outages and shutdowns → M3-L06, M4-L04
- Anatomy §7.5.6 · GFMAM §3.9 · Continuity and resilience → M4-L04, M6-L02
- Anatomy §7.3.1 · GFMAM §4.1 · Leadership → M9-L03, M2-L02
- Anatomy §7.4.1 · GFMAM §4.2 · Organisation → M9-L01
- Anatomy §7.4.2 · GFMAM §4.3 · Culture → M9-L03
- Anatomy §7.4.3 · GFMAM §4.4 · Competence → M8-L09
- Anatomy §7.4.4 · GFMAM §4.5 · Organisational change → M9-L01, M6-L06
- Anatomy §7.8.2 · GFMAM §4.6 · Knowledge → M7-L04
- Anatomy §7.8.1 · GFMAM §5.1 · Information strategy → M7-L01, M1-L09
- Anatomy §7.8.3 · GFMAM §5.2 · Data standards → M7-L02
- Anatomy §7.8.4 · GFMAM §5.3 · Information lifecycle → M7-L04, M6-L09
- Anatomy §7.8.5 · GFMAM §5.4 · Information systems → M7-L03
- Anatomy §7.8.6 · GFMAM §5.5 · Configuration → M7-L02, M6-L09
- Anatomy §7.7.2 · GFMAM §6.1 · Systems engineering → M3-L02
- Anatomy §7.7.1 · GFMAM §6.2 · Acquisition → M3-L03, M3-L02
- Anatomy §7.7.3 · GFMAM §6.3 · Reliability → M8-L02, M3-L04
- Anatomy §7.7.4 · GFMAM §6.4 · Operations → M1-L05, M8-L04
- Anatomy §7.7.5 · GFMAM §6.5 · Maintenance → M3-L06, M3-L04
- Anatomy §7.7.6 · GFMAM §6.6 · Incident response → M8-L07, M4-L04
- Anatomy §7.7.7 · GFMAM §6.7 · Repurposing and disposal → M8-L05, M3-L05
- Anatomy §7.5.8 · GFMAM §6.8 · Supply chain → M10-L01, M6-L10
- Anatomy §7.11.1 · GFMAM §7.1 · Impacts and outcomes → M1-L04, M5-L05
- Anatomy §7.10.1 · GFMAM §7.2 · Monitoring → M8-L06, M4-L05
- Anatomy §7.10.2 · GFMAM §7.3 · Continual improvement → M8-L08


- [IAM · Anatomy v4, July 2024 · §§3–7](https://theiam.org/media/5615/iam-anatomy-version-4-final.pdf)
- [GFMAM · Landscape v3.0, 2024 · §§1–7](https://gfmam.org/sites/default/files/2024-06/GFMAM_AM_Landscape_v3.0_English_2024.pdf)
