# Scheduling teaching example

Run from the repository root (Python 3 standard library):

```sh
python3 -I -B demo/scheduling_example.py
python3 verify_evidence.py
```

The standalone example illustrates two independent synthetic reads overlapping, then two explicitly ordered tasks finishing in order. It does not use Hermes, the original implementation, a model, network tools or production data.

The original scheduler passed seven controlled checks on the workstation and seven checks on an independent archive replay. Those historical [results](../evidence/reproduced-component-checks.json) and the [source fingerprint](../evidence/observations.json) are retained. The private original source and test harness are not distributed in this snapshot. The example neither reruns nor certifies those seven checks.
