/** Quick format check only. Parsing the document is still the worker's job. */
export function hasPdfHeader(data: Buffer): boolean {
  return /%PDF-\d\.\d/.test(data.subarray(0, 1024).toString("latin1"));
}
