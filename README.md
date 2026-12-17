# Save the Burnt Rice: A Three-Step Kitchen Rescue

Entry for the make.fun bounty
`u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea`.

`main.py` writes exactly three short steps, in English, to
`entry.txt` inside `MAKEFUN_OUTPUT_DIR` (default `/output`): stop
the cooking on a damp towel without stirring, spoon only the pale
top layer clear of the crust, then let a bread slice under a cover
absorb the burnt smell before fluffing gently with a fork.

Run it with:

```sh
python3 main.py
```

The output is deterministic and is read back and checked for the
three-step, 280-character limit before the program exits.
