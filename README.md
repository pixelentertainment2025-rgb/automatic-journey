# automatic-journey

This repository contains an end-to-end (E2E) testing scaffold using Playwright for an "automatic journey". It ships with Playwright config, a sample test, and CI.

## Prerequisites
- Node.js 18+ (Node 22 recommended)

## Setup
```bash
npm install
# Install browsers (first time only)
npx playwright install --with-deps chromium
```

## Run tests
- **Headless (default)**: `npm test`
- **Headed**: `npm run test:headed`
- **UI mode**: `npm run test:ui`
- **Open last report**: `npm run test:report`

## Configure base URL
Set `BASE_URL` to point at your app under test. Defaults to `https://example.com`.
```bash
BASE_URL="http://localhost:3000" npm test
```

## Test location
- Tests live in `tests/`. See `tests/automatic-journey.spec.ts` for an example that validates a homepage and attempts to click a navigation link if present.

## CI
A GitHub Actions workflow at `.github/workflows/e2e.yml` runs the Playwright tests on pushes and PRs. Artifacts include the HTML report.
