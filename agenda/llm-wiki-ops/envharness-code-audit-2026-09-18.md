# EnvHarness implementation provenance — September 18, 2026

Operational repository observations are kept outside paper-grounded wiki evidence.

- Official repository: https://github.com/google-research/envharness (also linked by PDF p. 1).
- Inspected default-branch commit: `fab7d57441f06b75c73a900e04561d4d7600f361`.
- The public README exposes experiment drivers for ALFWorld, WebArena, SWE-bench, OfficeQA and SpreadsheetBench, plus an RL folder. This is availability inspection, not successful reproduction.
- The PDF calls its operators Stage/Contract/Chain and maps them to Setups/Rules/Link in Appendix A. The inspected repository README uses Setup/Rules/Link. Keep paper terminology in evidence notes.
- README defaults use an OpenAI model, while paper tables use Gemini. A code default is not a reproduction of the paper setting.
- Frozen-backend and reusable-interface claims do not establish a hardened security sandbox, arbitrary mid-episode rollback, or correctly verified semantic composition.
- No external README claims are used as scientific evidence in sources/wiki beyond the paper-linked official-code provenance.
