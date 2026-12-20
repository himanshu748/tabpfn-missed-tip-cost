# When should you skip the model?

Each false alarm costs one unit. Regret measures how much more the full TabPFN-4 run costs than the best listed option. Simple constant actions can win at extreme prices. These are retrospective choices at fixed thresholds.

| Window | Miss cost | Lowest loss | Loss | Full model regret |
|---|---|---|---|---|
| week | 0.25 | always negative | 2230.25 | 1291.75 |
| week | 0.5 | tabpfn4 399,656 | 4006.0 | 0.0 |
| week | 1 | tabpfn4 399,656 | 4974 | 0 |
| week | 2 | tabpfn4 399,656 | 6910 | 0 |
| week | 5 | always positive | 11079 | 1639 |
| month | 0.25 | always negative | 2178.0 | 1350.75 |
| month | 0.5 | tabpfn4 1,736,579 | 3955.5 | 0.0 |
| month | 1 | tabpfn4 1,736,579 | 4809 | 0 |
| month | 2 | tabpfn4 1,736,579 | 6516 | 0 |
| month | 5 | always positive | 11288 | 349 |

[Try the interactive demo](https://himanshu748.github.io/tabpfn-workshop/missed/) · [Reproduce the comparison](https://github.com/himanshu748/tabpfn-workshop/blob/main/STUDIES.md)
