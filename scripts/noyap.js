#!/usr/bin/env node
// NoYap tools by nyxora_xd: yap lint + token estimate. No dependencies.
const FILLER = [/\bgreat question\b/i, /\bi'?d be happy to\b/i, /\blet me\b/i,
  /\bi'?ll now\b/i, /\bas an ai\b/i, /\bit'?s important to note\b/i,
  /\bin conclusion\b/i, /\bhope this helps\b/i, /\bfeel free to\b/i,
  /\bplease note\b/i, /\bbasically\b/i, /\bactually\b/i,
  /\bjust to clarify\b/i, /\bsorry\b/i, /\bcertainly\b/i, /\bof course\b/i,
  /\bhappy to help\b/i];

function lint(text) {
  const hits = FILLER.filter(p => p.test(text)).map(String);
  const words = text.split(/\s+/).filter(Boolean).length;
  const sentences = Math.max(1, (text.match(/[.!?]+/g) || []).length);
  const score = hits.length * 2 + (words > 120 ? 1 : 0) + (words / sentences > 25 ? 1 : 0);
  return { words, filler_hits: hits, yap_score: score, verdict: score <= 2 ? "OK" : "CUT" };
}
function tokens(text) {
  return Math.max(text.split(/\s+/).filter(Boolean).length, Math.round(text.length / 4));
}
if (require.main === module) {
  const [cmd, ...rest] = process.argv.slice(2);
  if (!["lint", "tokens"].includes(cmd) || !rest.length) {
    console.log('usage: noyap.js lint|tokens "<text>"'); process.exit(2);
  }
  const text = rest.join(" ");
  console.log(cmd === "lint" ? JSON.stringify(lint(text)) : tokens(text));
}
module.exports = { lint, tokens };
