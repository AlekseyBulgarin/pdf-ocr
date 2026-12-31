import test from "node:test";
import assert from "node:assert/strict";
import { estimateOcrRange } from "./frontend/lib/estimate-ocr.ts";
import { validateFullName, validateEmail, validatePassword } from "./frontend/lib/auth-validation.ts";

test("tiny scans get a nonzero interval", () => {
  const result = estimateOcrRange(1, "force_ocr");
  assert.deepEqual([result.pagesApprox, result.minutesMin, result.minutesMax], [1, 1, 2]);
});

for (const [mode, min, max] of [
  ["skip_text", 3, 12],
  ["redo_ocr", 6, 22],
  ["force_ocr", 8, 30],
]) {
  test("60 MiB scan in " + mode, () => {
    const result = estimateOcrRange(60 * 1024 ** 2, mode);
    assert.deepEqual([result.pagesApprox, result.minutesMin, result.minutesMax], [333, min, max]);
    assert.ok(result.label.includes(min + "–" + max));
  });
}

for (const [name, validate, input, valid] of [
  ["hyphenated name", validateFullName, " Анна-Мария ", true],
  ["single letter", validateFullName, "Я", false],
  ["name length limit", validateFullName, "А".repeat(120), true],
  ["oversized name", validateFullName, "А".repeat(121), false],
  ["trimmed address", validateEmail, " a@example.org ", true],
  ["space in address", validateEmail, "a b@example.org", false],
  ["minimum length", validatePassword, "Abcdef1!", true],
  ["too short", validatePassword, "Abcde1!", false],
  ["missing digit", validatePassword, "Abcdefg!", false],
  ["missing capital", validatePassword, "abcdef1!", false],
  ["missing symbol", validatePassword, "Abcdef12", false],
]) {
  test(name, () => assert.equal(validate(input) === null, valid));
}
