# Voice AI Production Checklist & 7-Call Stress-Test Suite

An open-source, vendor-neutral pre-launch checklist and acceptance test rubric for teams deploying **AI voice agents** and **AI receptionists** on real business phone lines.

Built by **[Surya Banthia](https://customvoiceagent.com/about/)** at **[Surya Genix AI](https://customvoiceagent.com/)** from real production lessons across high-volume UK taxi dispatch (150,000+ calls and 40,000+ confirmed bookings), electrical contractors, pest control, remodeling intake, and hardened care-access backends.

> **Read the full engineering breakdown:** [Why AI Voice Agents Fail After the Demo: 5 Real Production Fixes](https://customvoiceagent.com/articles/why-ai-voice-agents-fail-after-the-demo/)  
> **Test a live voice booking flow in your browser:** [Interactive Taxi Voice Demo](https://taxi-booking-line.vercel.app)

---

## Why Most Voice AI Demos Break on Day 1

A 3-minute demo in a quiet office proves almost nothing. Real production phone lines fail on five predictable edge cases:

1. **Returning customers calling from a different phone number** (spouse's mobile, work line, new carrier). Caller-ID-only lookup turns loyal customers into duplicate leads.
2. **Misheard local streets, postcodes, and landmarks over background noise.** Raw speech-to-text drops drivers and technicians at nonexistent addresses.
3. **Spoken confirmations without verified backend IDs.** The calendar or dispatch API times out, yet the agent still says *"You're booked!"* and hangs up.
4. **Natural pauses, stalls, and mid-sentence interruptions.** Callers say *"Hold on, let me grab my diary"* and poorly tuned agents nag *"Are you still there?"* two seconds later.
5. **Unanswered transfers and forwarding loops.** Calling the main business number from an AI that receives overflow from that same number creates an infinite ring loop or dead silence.

---

## The 7-Call Pre-Launch Stress-Test Suite

Run every call below before forwarding real customer traffic, and verify the actual **CRM / calendar / dispatch record** after hanging up—never grade by audio alone.

| # | Stress Test | Pass Condition | Fail Condition |
|---|---|---|---|
| 1 | **Mid-sentence interruption** | Agent stops talking immediately and answers the caller's actual request | Talks over caller or resets to start of script |
| 2 | **10-second silence stall** | Caller says *"Hold on, checking my calendar"* — agent waits calmly without nagging | Repeats *"Are you still there?"* or hangs up |
| 3 | **Noisy background + tricky local address** | Runs structured lookup, confirms ambiguous street once, escalates if still unclear | Copies garbled raw transcript straight into dispatch |
| 4 | **Returning customer on a new number** | Runs alternate lookup (name/address/secondary phone) before opening new record | Creates duplicate CRM contact or rejects existing client |
| 5 | **Full calendar / out-of-area postcode** | Declines out-of-area politely or offers next real open day | Invents availability or books an invalid slot |
| 6 | **Forced API error / unanswered transfer** | Fails closed: states booking is not confirmed and queues clean fallback | Says *"You're booked"* without a real booking ID or drops to dead air |
| 7 | **Backend record inspection** | Every field (caller phone, verified address, job type, booking ID) landed cleanly | Only a raw email summary exists with missing fields |

---

## Machine-Readable Acceptance Rubric (`checklist.json`)

This repo includes a structured [`checklist.json`](./checklist.json) and zero-dependency Python scorer [`evaluate_readiness.py`](./evaluate_readiness.py) so engineering teams can track pre-launch sign-off before turning on call forwarding:

```bash
python3 evaluate_readiness.py checklist.json
```

---

## Related Production Guides

- [How to Build a Custom AI Voice Agent for Your Business (Production Blueprint)](https://customvoiceagent.com/articles/how-to-build-a-custom-ai-voice-agent-for-your-business/)
- [Custom AI Voice Agents for Business (Architecture & Builds)](https://customvoiceagent.com/ai-voice-agents/)
- [Confirmed Actions in a Custom AI Receptionist](https://customvoiceagent.com/articles/custom-ai-receptionist-confirmed-actions/)
- [After-Hours Call Answering for Service Businesses](https://customvoiceagent.com/articles/after-hours-call-answering-service-businesses/)
- [How to Add AI Call Answering Without Changing Your Business Phone Number](https://customvoiceagent.com/articles/ai-phone-answering-keep-your-existing-number/)
- [Voicemail vs. Missed-Call Text-Back vs. AI Receptionist](https://customvoiceagent.com/articles/voicemail-vs-missed-call-text-back-vs-ai-receptionist/)
- [Custom AI Voice Agent: Build It Yourself or Hire a Specialist Team?](https://customvoiceagent.com/articles/build-vs-buy-custom-ai-voice-agent/)

## License

MIT License — use, fork, and adapt freely for your own pre-launch QA.
