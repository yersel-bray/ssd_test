import { expect, test } from "@playwright/test";

test.describe("Todos", () => {
  const email = `todo-${Date.now()}@example.com`;

  test.beforeEach(async ({ page }) => {
    // Register and login
    await page.goto("/register");
    await page.fill('[data-testid="fullname-input"]', "Todo User");
    await page.fill('[data-testid="email-input"]', email);
    await page.fill('[data-testid="password-input"]', "securepass123");
    await page.click('[data-testid="register-button"]');
    await expect(page.locator('[data-testid="user-name"]')).toBeVisible({
      timeout: 10000,
    });
  });

  test("should show empty state when no todos exist", async ({ page }) => {
    await expect(page.locator('[data-testid="empty-state"]')).toBeVisible();
  });

  test("should create a new todo", async ({ page }) => {
    await page.fill('[data-testid="todo-title-input"]', "Buy groceries");
    await page.click('[data-testid="add-todo-button"]');

    await expect(page.locator("text=Buy groceries")).toBeVisible();
  });

  test("should toggle todo completion", async ({ page }) => {
    // Create a todo
    await page.fill('[data-testid="todo-title-input"]', "Toggle me");
    await page.click('[data-testid="add-todo-button"]');
    await expect(page.locator("text=Toggle me")).toBeVisible();

    // Toggle it
    const checkbox = page.locator('input[type="checkbox"]').first();
    await checkbox.click();

    // Verify it has line-through style
    await expect(page.locator(".line-through")).toBeVisible();
  });

  test("should delete a todo", async ({ page }) => {
    // Create a todo
    await page.fill('[data-testid="todo-title-input"]', "Delete me");
    await page.click('[data-testid="add-todo-button"]');
    await expect(page.locator("text=Delete me")).toBeVisible();

    // Delete it
    await page.locator('button:has-text("Delete")').first().click();

    await expect(page.locator("text=Delete me")).not.toBeVisible();
  });
});
