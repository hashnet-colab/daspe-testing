# Connecting AI agents

An agent is software that orders or uses services for a company. In daSPE an agent never acts on its own authority. It is bound to the edge of the company that owns it, and every order passes one door.

## What an agent holds

| | What it says | Who issues it |
|---|---|---|
| **Mission Passport** | This agent instance belongs to this company and is in force. | the daSPE operator, for the company |
| **Mission Visa** | What this agent may do: which services, in which time window, up to which ceilings. Signed, and it can be suspended or revoked. | the company, within what the operator has admitted |

## What the door asks

At every order the door asks three things, in this order:

1. **Passport** — is this agent, with this credential, of this company, in force?
2. **1GUARD policy decision** — given the Visa's authority (signature, issuer, delegation, status), is this action covered? The answer is ALLOW or BLOCK with reasons.
3. **Mission Visa door** — mandate, scope, currency and budget.

For each use after an admitted order, the accounting service enforces the resulting authorisation for that party, service and time window.

A refusal at any of the three is a signed record. It admits nothing and bills nothing.

## Refusals shown in the tests

| What was tried | Who refused | Reason |
|---|---|---|
| a use with no mandate named | Visa door | `MANDATE_REQUIRED` |
| a use of a service the Visa does not name | 1GUARD | `TOOL_NOT_GRANTED` |
| a use under another agent's Visa | Visa door | `MANDATE_NOT_IN_FORCE` |
| a use after the Visa was revoked | 1GUARD | `STATUS_REVOKED` |
| a use or an order after the Passport was suspended | Passport | suspended |
| a use by an identity with no Passport | Passport | `NO_PASSPORT` |
| a use after the Visa's time window ended | accounting service | `MANDATE_NOT_IN_FORCE` |

In the run that placed these on purpose beside full traffic, each refused record billed nothing, all other identities traded as before, and the second computation was equal to the closing in 6 of 6 periods.

## Measured at the door (one core)

| Identities | Full check, median | of which Passport | 1GUARD | Visa door |
|---|---|---|---|---|
| 1 | 2.3 ms | 1.4 ms | 0.6 ms | 0.4 ms |
| 100 | 65 ms | 64 ms | 0.7 ms | 0.4 ms |
| 1,120 | 704 ms | 703 ms | 0.7 ms | 0.4 ms |

The 1GUARD decision and the Visa door do not depend on the number of identities.

## Connecting an agent of your own

1. Tell the operator which agents act for your company and for which services.
2. Each agent receives a Passport under your company's identity.
3. You issue each agent a Visa: the services it may order or use, the window, the ceilings.
4. The agent presents both at the door with every order.
5. To stop an agent, revoke its Visa or have its Passport suspended. From the next check it is refused.

Any agent framework can be used. What daSPE needs from an agent is that it presents its Passport and Visa at the door and that its company's edge records the use.

Allowed is not delivered, and allowed is not billed: a decision at the door is evidence that a mandate covered an action at a moment.
