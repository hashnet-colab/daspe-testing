# Onboarding, step by step

What a company does to take part, from the first conversation to the first half-hourly closing that carries its records.

## 1. Name one real process

Choose one existing business process in which your company either provides a service to another participant or uses one:

- as a **provider**: a served model, GPU or CPU time, storage, connectivity, an application workload;
- as a **customer**: data and a processing request that you send to a provider, and a result you use in day-to-day operations.

Name the person who runs that service. That person is the contact for the steps below.

## 2. Name the meter

Say how the use of that process is measured today and in which unit: GPU-seconds from the scheduler, tokens from the service counters, CPU-seconds, calls, hours, records. daSPE does not replace your meter. It takes the reading your meter already produces. See [The edge and the meter](EDGE.md).

## 3. Receive your identity and your edge

The daSPE operator issues to each company:

- its identity in daSPE;
- the edge package for its environment, bound to that identity;
- the price list entry for each offer it publishes, in the accounting unit of the test.

The signing key of the edge is created on your side and stays there. Only its public half is registered.

## 4. Run the edge and connect the meter

Start the edge in your own environment and point your meter at it. From this moment every use is recorded at its source and signed by you.

## 5. Connect your agents, if you use them

If software agents order or use services for you, each receives a Mission Passport and a Mission Visa. See [Connecting AI agents](AGENTS.md).

## 6. First closing

In the first period after connection:

- your records appear in the half-hourly closing;
- the other side's records of the same uses are matched with yours;
- you receive your statement and, as a customer, your bill;
- the closing is recomputed by the verification service and sealed on the evidence rail.

If the two sides of a use differ, the case is kept with both signed records and shown to both parties.

## What stays with you

Your data, the content of your records, your signing key and your meter. What leaves your environment is the signed record of each use: who, which service, how much, in which unit, in which period.
