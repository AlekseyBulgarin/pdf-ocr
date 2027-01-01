import test from "node:test";
import assert from "node:assert/strict";
import { hasPdfHeader } from "./src/lib/pdf.ts";

test("accepts PDF headers with a version and a short preamble", () => {
  for (const header of ["%PDF-1.7", "%PDF-2.0", "\n%PDF-1.4"]) {
    assert.equal(hasPdfHeader(Buffer.from(header)), true);
  }
});

test("rejects empty, mislabeled and truncated uploads", () => {
  for (const content of ["", "not a pdf", "%PDF-", "%PDF-1x4", " ".repeat(1024) + "%PDF-1.7"]) {
    assert.equal(hasPdfHeader(Buffer.from(content)), false);
  }
});
