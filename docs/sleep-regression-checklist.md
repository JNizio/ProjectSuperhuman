# Sleep reconstruction regression checklist

Use these checks before releasing changes to the Health Connect sleep pipeline. These are proposed manual acceptance checks, not executed automated tests.

| Scenario | Expected behaviour |
| --- | --- |
| One overnight session crossing midnight | One overnight episode; elapsed duration remains correct. |
| Two compatible overnight blocks separated by a gap | Reconstruction retains both source IDs and preserves the gap as unknown unless the source explicitly records wakefulness. |
| Separate daytime nap | Nap remains distinct from the overnight episode where classification permits. |
| Repeated sync of unchanged records | No duplicate source records or canonical episodes. |
| Missing stage data | Missing stages are not invented; interpretation communicates uncertainty. |
| Overlapping source records | Overlapping time is not counted twice in interpreted duration. |
| Permission denied or revoked | Sync reports the access problem without deleting previously stored records. |
| Time-zone or daylight-saving transition | Duration uses elapsed time; local display remains consistent with recorded timestamps. |

## Release verification

- Compare raw source records before and after reconstruction.
- Confirm recorded and interpreted sleep remain distinguishable in the UI.
- Record expected versus observed results, device and Android version, and any unresolved failures.
- Do not treat this checklist as evidence that the implementation already passes these checks.
