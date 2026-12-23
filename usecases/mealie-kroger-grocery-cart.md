# Recipes to Grocery Cart (Mealie and Kroger)

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#personal-productivity) · **Personal Productivity**

| At a glance | Details |
| --- | --- |
| **Outcome** | A tidy recipe library, scaled portions, and a weekly grocery pickup cart ready for review. |
| **Requires** | Self-hosted Mealie; Kroger account and developer API access; author integration is private. |
| **Available** | Case study |
| **Validation** | Based on the excerpt Nous publishes on its official user stories page; the original Reddit thread was not opened for this catalog. Workflow not run. |
<!-- catalog-summary:end -->

**Class:** Independent deployment · **Confidence:** Medium · **Demo status:** Case study; private integration

## Pain Point

Saved recipes are messy: inconsistent ingredients, wrong portions, and no link to the shop. Someone still turns them into a cart every week.

## What It Does

The author had Hermes clean up a family recipe collection in Mealie, match ingredients to Mealie's own entries, and scale meals to three adults. After finding that Kroger offers an API, they had Hermes plan access to their pickup cart, which it now fills weekly.

## Setup

The author's integration is not in the excerpt. A generic version:

1. Back up Mealie, then create an API token for a dedicated user.
2. Register an application on Kroger's developer site and authorize your account.
3. Have Hermes build a small skill for each API. Test Mealie changes on a few recipes first.
4. Save a preferred product for each common ingredient so matches stay consistent.
5. Schedule the weekly cart, then review and check out yourself.

## Prompts

The author's prompts are not in the excerpt. An adaptation:

```text
Using this week's Mealie meal plan, scale each recipe to three adults and
combine the ingredients. Leave out the pantry staples on my list.
Add my saved product for each item to the Kroger pickup cart.
List every substitution, missing item, and quantity you were unsure about.
Do not check out.
```

## Skills Needed

- Custom skills or MCP servers for Mealie and Kroger
- Hermes cron
- Messaging gateway for the review list

## Notes

- Do not rely on the agent for allergies. Check labels and every substitution yourself.
- Check units: "1 onion" and "1 lb onions" are easily confused.
- Kroger API access and availability depend on region and its developer terms.
- Keep payment and checkout manual.

## Sources

- First-person post by the builder: <https://www.reddit.com/r/hermesagent/comments/1x1t4kd/>
- Curated excerpt on the official user stories page: <https://hermesagent.com/docs/user-stories>
- Hermes Agent: <https://github.com/NousResearch/hermes-agent>
