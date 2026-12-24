# Check an Expected Backlink

<!-- catalog-summary:start -->
[← Browse use cases](../README.md#content--marketing) · **Content & Marketing**

| At a glance | Details |
| --- | --- |
| **Outcome** | Whether a page links to the URL you expect, with the anchor text, rel values and nofollow status. |
| **Requires** | LinkBunny Placement Checker plugin; Hermes 0.23.4 or later; two public HTTPS URLs. |
| **Available** | Plugin |
| **Validation** | For the Hermes catalog pull request opened 2026-11-26, one check ran in an empty Hermes 0.23.4 profile without a model. On 2026-12-24, the plugin's developer ran the first prompt in Hermes 1.1.0 with gpt-6.3-astra, and it returned found with nofollow. They then pasted the second prompt, which asked for the missing URLs. At their request, their coding agent supplied two public URLs and approved the check, which returned found with nofollow. |
<!-- catalog-summary:end -->

**Class:** Ecosystem integration · **Confidence:** Medium · **Demo status:** Docs + runbook

## Pain Point

A directory says your listing is live, or a site owner says they added your link. An SEO audit of your own site won't show whether that other page links to the right URL, or whether the link is nofollow.

## What It Does

You give Hermes two URLs: the page that should have the link, and the URL it should point to. The LinkBunny Placement Checker plugin fetches the page's HTML and returns the matching links with their anchor text, `rel` values and nofollow status.

## Setup

Requires Hermes 0.23.4 or later. The plugin is in the Hermes catalog and needs no account or API key:

```bash
hermes plugins install linkbunny-placement-checker --no-enable
hermes plugins enable linkbunny-placement-checker
```

Start a new Hermes session after enabling it.

## Prompts

Try it on a sample page first:

```text
Use inspect_placement to check one page for one link.

publishedPageURL: https://getlinkbunny.com/sandbox/chatgpt/reviewer-1/resources/
expectedDestinationURL: https://getlinkbunny.com/sandbox/chatgpt/partner-1/

Report the outcome, anchor text, rel values and any issues.
```

Hermes 1.1.0 asks for approval before each check and labels it "Dangerous Command". The plugin tells Hermes to ask you first. The checker reads the page and doesn't change it. Look at the two URLs, then choose **Allow once**.

Expect `found`, with one matching link:

- Anchor text: "ChatGPT synthetic partner 1"
- `rel`: `nofollow`
- Nofollow: true

Then check your own link:

```text
Use inspect_placement to check one page for one link.

publishedPageURL: <the page that should link to me>
expectedDestinationURL: <the exact URL on my site>

If either URL is missing, ask me for it. Don't guess.
Report the outcome, anchor text, rel values and any issues.
If the outcome is not_found, remind me to check the page in a browser.
```

If you leave out a URL, Hermes should ask you for it before running a check. If its question times out, paste both URLs into the chat. The result then depends on the two URLs you give it. If you try a page that you know doesn't have the link, expect `not_found`, as long as the checker can read the page.

## Reading the result

| Outcome | What it means | What to do |
| --- | --- | --- |
| `found` | At least one matching link is in the HTML. | Compare the URL, anchor text and `rel` with what you expected. |
| `not_found` | The page loaded, but the HTML it returned has no matching link. The link could still show up in a browser. | Check that the URLs aren't swapped, then open the page in a browser. |
| `indeterminate` | The page couldn't be read, for example because it returned a 403. You don't know yet whether the link is there. | Don't count the link as missing. Open the page in a browser. |

## Skills Needed

- Hermes plugin system
- `linkbunny-placement-checker` plugin

## Notes

- Test run: on 2026-12-24, the plugin's developer ran the first prompt in Hermes 1.1.0 with gpt-6.3-astra, and it returned found with nofollow. They then pasted the second prompt, which asked for the missing URLs. At their request, their coding agent supplied two public URLs and approved the check, which returned found with nofollow.
- The checker reads HTML and doesn't run JavaScript. A link added by a script can be visible in your browser and still come back as `not_found`.
- A challenge or sign-in page that loads normally can also come back as `not_found`.
- If the URL you expect redirects, a link to the address it ends up at also matches. A link to some other address that redirects to yours doesn't.
- A tracking link such as `/go?url=...` doesn't match either.
- Query strings count. `https://example.com/?ref=a` and `https://example.com/` are different URLs.
- Nofollow status comes from the link's `rel`. The checker doesn't report a page-wide nofollow set in a robots meta tag or header.
- Both URLs are sent to LinkBunny's hosted server. Use public HTTPS URLs without tokens or private parameters.
- Without the plugin, open the page, inspect the link and read its `href` and `rel`. That also covers links added by JavaScript.

## Sources

- Official Hermes catalog page with setup, limits and privacy notes: <https://hermesagent.com/marketplace/linkbunny-placement-checker>. I'm contributing this page and I make LinkBunny, including this plugin.
- Merged Hermes catalog pull request: <https://github.com/NousResearch/hermes-agent/pull/160250>
