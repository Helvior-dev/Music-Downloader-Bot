# Plan

| Order | Task | Depends on | Verification |
|---|---|---|---|
| 1 | Document the archive and upload blocker. | — | Match README, handler and downloader behavior. |
| 2 | If maintenance is approved, validate upload limits and test with mocked Telegram. | Separate approval | Confirm allowed delivery size and a controlled failure above it. |
| 3 | Consider a live smoke test only if reactivated. | 2, permission | Deliver one eligible test track without overwriting or leaking local data. |

Independent: archive documentation does not depend on testing or reactivation. No reactivation is approved.
