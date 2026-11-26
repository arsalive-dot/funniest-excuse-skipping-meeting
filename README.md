# The Funniest Excuse for Skipping a Meeting

[![Competition](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163.svg)](https://make.fun/c/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)
[![Rank](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163/arsalive-dot/funniest-excuse-skipping-meeting/rank.svg)](https://make.fun/c/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)
[![Reward](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163/arsalive-dot/funniest-excuse-skipping-meeting/reward.svg)](https://make.fun/c/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)

One razor-sharp line, 200 characters or fewer, that gets you out of a pointless meeting — entered in [The Funniest Excuse for Skipping a Meeting](https://make.fun/c/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163) on [make.fun](https://make.fun).

## The entry

> Sorry, I'm already in a meeting about this meeting — and the minutes confirm I don't need to be at either one.

## How it works

`main.py` (Python 3, standard library only) writes the entry deterministically to `/output/entry.txt` via a temporary file, `os.replace`, and mode `0644`. It self-checks the competition gate first: the entry must be 1–200 characters and not only white space.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
