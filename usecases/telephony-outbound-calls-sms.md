# Outbound Calls and Texts (Twilio, Bland.ai, Vapi)

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#interfaces--integrations) · **Interfaces & Integrations**

| At a glance | Details |
| --- | --- |
| **Outcome** | Confirmed phone calls and texts from a number your agent owns, with inbound texts checked by polling. |
| **Requires** | Official telephony skill; Twilio account and number; optional Bland.ai or Vapi account for conversational calls. |
| **Available** | Skill |
| **Validation** | Official skill source and a first-person walkthrough reviewed; no calls or texts were placed. |
<!-- catalog-summary:end -->

**Class:** Official integration · **Confidence:** High · **Demo status:** Official optional skill

## Pain Point

Some tasks still need a phone: a reminder that must ring, an alert away from chat apps, or a business that only takes bookings by phone.

## What It Does

The official `telephony` skill gives Hermes three routes:

| Need | Route |
| --- | --- |
| Own a number, text, or play a spoken message | Twilio |
| Simplest conversational AI call | Bland.ai |
| Conversational call from your own number | Twilio number imported into Vapi |

Inbound texts are collected by polling Twilio, so no public webhook is needed.

## Setup

```bash
hermes skills install official/productivity/telephony
SCRIPT="$(find ~/.hermes/skills -path '*/telephony/scripts/telephony.py' -print -quit)"

python "$SCRIPT" save-twilio AC... your_auth_token
python "$SCRIPT" twilio-search --country US --area-code 702 --limit 5
python "$SCRIPT" twilio-buy "+17025551234" --save-env   # paid
python "$SCRIPT" diagnose
```

Test with your own verified phone first:

```bash
python "$SCRIPT" twilio-call "+15551230000" --message "This is a test call from Hermes."
```

Check for new texts later:

```bash
python "$SCRIPT" twilio-inbox --since-last --mark-seen
```

## Prompts

The skill's own example of a conversational call:

```text
Call the dental office, ask for a cleaning appointment on Tuesday afternoon,
and if they do not have Tuesday availability, ask for Wednesday or Thursday
instead.
```

## Skills Needed

- `official/productivity/telephony`
- Twilio, plus Bland.ai or Vapi for two-way AI calls

## Notes

- The skill requires confirmation before every call or text and forbids emergency numbers, spam, and impersonation.
- Rules on AI voices, call recording, and automated texts vary by country and state. Check them, and tell the person they are speaking to an AI.
- It is not a live inbound phone line. For calls routed into Hermes, see [Inkbox](inkbox-email-phone-identity.md).
- Twilio trials generally reach only numbers you have verified.
- Some services reject internet-based numbers for verification codes.

## Sources

- Official skill documentation: <https://hermesagent.com/docs/user-guide/skills/optional/productivity/productivity-telephony>
- First-person Twilio walkthrough: <https://www.namehero.com/blog/hermes-setup-twilio-outbound-phone-calls/>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
