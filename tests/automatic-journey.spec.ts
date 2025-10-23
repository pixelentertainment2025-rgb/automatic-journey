import { test, expect } from '@playwright/test';

// Basic automatic journey example against example.com
// Replace baseURL via BASE_URL env for real app journeys

test.describe('automatic journey', () => {
  test('home page loads and has expected title', async ({ page }, testInfo) => {
    await page.goto('/');
    await expect(page).toHaveTitle(/Example Domain|Welcome|Home/i);

    const h1 = page.locator('h1');
    await expect(h1).toHaveCount(1);

    // Log test artifacts path for debugging
    testInfo.attach('baseURL', { body: (process.env.BASE_URL || 'https://example.com'), contentType: 'text/plain' });
  });

  test('navigation link works if present', async ({ page }) => {
    await page.goto('/');
    const link = page.locator('a', { hasText: /More information|Learn|Docs/i });
    if (await link.count()) {
      await link.first().click();
      await expect(page).toHaveURL(/https?:\/\//);
    } else {
      test.skip(true, 'No navigation link found on page');
    }
  });
});
