# Monetization Reference

Use this only when the intake form has `"monetization.enabled": true`.

## Supported Paid Surface

The full source repo can support:

- Telegram Stars contribution buttons.
- A paid CTA such as Plus review, manual audit, expert call, or implementation package.
- B2B/group pilot report or aggregate usage report.
- Paid-intent tracking in local SQLite events.

## Required Configuration

Set these in the deployed `.env` only when paid functions are requested:

```env
PAID_FEATURES_ENABLED=1
DONATION_STAR_AMOUNTS=10,25,50
```

The form decides amounts and wording. Do not hard-code Business Navigator pricing into another domain.

## BotFather And Telegram Checks

After enabling monetization:

1. Ensure `/donate`, `/plus`, and `/b2b` or the domain-specific equivalents are registered only if they are valid for the project.
2. Verify buttons appear in main and after-finish keyboards.
3. Verify Stars invoice creation in Telegram if Telegram Stars is used.
4. Verify paid-intent events are stored locally.
5. Verify privacy copy explains what is recorded.

## Safety

Do not claim real revenue collection unless a live Telegram payment event was completed. If the flow only captures contact intent, report it as lead capture, not payment.

Do not enable monetization in the free non-commercial demo source repo. Use the full source repo or a paid-enabled fork.
