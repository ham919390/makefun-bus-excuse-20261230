# Bus Excuse — make.fun one-liner

[make.fun bounty](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64) · [Python 3](https://www.python.org/) · [MIT License](LICENSE)

A one-sentence entry spoken by the bus itself, excusing driving right past your stop.

> I swear I meant to stop, but you waved so politely I mistook you for someone just saying goodbye to the 7:42 to work.

## Run

```sh
python3 main.py
```

This prints the sentence and writes `entry.txt` into `MAKEFUN_OUTPUT_DIR` if that environment variable is set, otherwise into the current directory. Standard library only; no dependencies.
