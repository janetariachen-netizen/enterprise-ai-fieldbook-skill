# Choosing a first AI workflow pilot

A field guide for teams selecting a pilot, checking the data behind it and assigning a reviewer. Start with a decision that one team can observe and measure.

## Compare two workflows

The [filled six-factor scorecard](examples/pilot-scorecard.csv) compares two fictional manufacturing workflows. Each score runs from 1 to 5, with 5 meaning the team is better prepared. The order-status draft scores 27/30 and has a reviewer. The replenishment suggestion scores 17/30 and waits for missing inventory definitions. Use the [first-workflow guide](https://supercaly.com/en/insights/how-to-choose-first-ai-workflow/#pilot-scorecard) when replacing the example scores with evidence from your team.

## Check inventory data readiness

Run the sample with Python 3 from the repository root. Its [three invented stock records](examples/inventory.csv) use whole units. For this exercise available stock equals on-hand minus allocated at the same site.

```sh
python3 examples/check_inventory.py
```

```text
BOX-01 | 70 each available
BOX-02 | hold: missing unit
BOX-03 | hold: missing allocated
```

A blank allocation needs a warehouse check. An empty unit needs an item-master lookup. Both rows stay out of replenishment suggestions until the owner resolves the field. The [inventory checklist](https://supercaly.com/en/insights/inventory-agent-data-readiness/#sample-stock) shows how to record the decision.

## Plan the trial

Use the [skill instructions](SKILL.md), [discovery questions](references/discovery.md) and [pilot and ROI notes](references/pilot-and-roi.md) to document ownership, a baseline, a review point and a stopping condition.
