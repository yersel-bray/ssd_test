import { expect, test } from "@playwright/test";

test.describe("Authentication", () => {
  test("should register a new user and redirect to todos", async ({
    page,
  }) => {
    await page.goto("/register");

    await page.fill('[data-testid="fullname-input"]', "Test User");
    await page.fill('[data-testid="email-input"]', `test-${Date.now()}@example.com`);
    await page.fill('[data-testid="password-input"]', "securepass123");
    await page.click('[data-testid="register-button"]');

    await expect(page.locator('[data-testid="user-name"]')).toBeVisible({
      timeout: 10000,
    });
    await expect(page.locator('[data-testid="user-name"]')).toContainText(
      "Test User",
    );
  });

  test("should login with valid credentials", async ({ page }) => {
    const email = `login-${Date.now()}@example.com`;

    // Register first
    await page.goto("/register");
    await page.fill('[data-testid="fullname-input"]', "Login User");
    await page.fill('[data-testid="email-input"]', email);
    await page.fill('[data-testid="password-input"]', "securepass123");
    await page.click('[data-testid="register-button"]');
    await expect(page.locator('[data-testid="user-name"]')).toBeVisible({
      timeout: 10000,
    });

    // Logout
    await page.click('[data-testid="logout-button"]');
    await expect(page).toHaveURL(/\/login/);

    // Login
    await page.fill('[data-testid="email-input"]', email);
    await page.fill('[data-testid="password-input"]', "securepass123");
    await page.click('[data-testid="login-button"]');

    await expect(page.locator('[data-testid="user-name"]')).toContainText(
      "Login User",
    );
  });

  test("should show error for invalid login", async ({ page }) => {
    await page.goto("/login");

    await page.fill('[data-testid="email-input"]', "wrong@example.com");
    await page.fill('[data-testid="password-input"]', "wrongpassword");
    await page.click('[data-testid="login-button"]');

    await expect(page.locator('[data-testid="login-error"]')).toBeVisible();
  });

  test("should redirect unauthenticated users to login", async ({ page }) => {
    await page.goto("/");
    await expect(page).toHaveURL(/\/login/);
  });
});
