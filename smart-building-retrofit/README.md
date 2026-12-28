# Smart building retrofit · lighting simulator

![Lighting dashboard showing 30 kWh saved in a synthetic week with a 19:00 cutoff](dashboard.webp)

Run `python model.py` with Python 3.10+ and open the generated **dashboard.html** locally. Move the cutoff from 19:00 to 22:00. Weekly savings should drop from 30 kWh to zero. At 16:00 the model preserves occupied hours.

The simulated weekday baseline runs 07:00–22:00. A seeded generator models occupancy from 08:00 to 18:00. Each active hour consumes 2 kWh. The model assumes perfect occupancy sensing and ignores standby power.

```mermaid
flowchart TD
    A[Weekday schedule] --> C[Lighting decision]
    B[Simulated occupancy] --> C
    C --> D[Hourly energy model]
    D --> E[Local dashboard]
```

[Home Assistant example](lighting.yaml) illustrates shutdown only, including a delayed vacancy trigger. It uses fictional entities and has no physical connection. The hourly model does not simulate the ten-minute delay. No KNX or LonWorks drivers are included.

[My published retrofit study](https://urn.fi/URN:NBN:fi:amk-2026111830915) inspired this exercise. All inputs are synthetic and the results are independent of the study.
