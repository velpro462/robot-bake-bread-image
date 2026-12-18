# One Image: A Friendly Robot Trying to Bake Bread

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/velpro462/robot-bake-bread-image/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/velpro462/robot-bake-bread-image/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

## The image

A tiny, round, cream-white kitchen robot stands on a flour-dusted wooden
counter in warm morning light, beaming with total, oblivious pride. Its chef
hat has slipped askew, flour dusts its head and cheeks, and a flour handprint
is stamped on its belly. With both little hands it presents its masterpiece
to the viewer: a golden sourdough loaf almost as wide as the robot itself,
absurdly lopsided — one end bulges up tall and round while the other sags
away into a thin, drooping tail. The joke lands in one glance: immense pride,
crooked bread. A soft teal kitchen, a round window and one blurred shelf sit
behind it, kept quiet so the robot and its loaf own the frame. No text
anywhere in the picture.

## Why it won

Built MAX-style: 15 concepts were generated and every one was scored against
the judging criteria in their own order — (1) on-subject: tiny earnest robot,
flour-dusted, proudly holding a hilariously lopsided sourdough; (2) comedic
timing; (3) character charm; (4) visual clarity; (5) craft and finish — each
out of 10, 50 total. The top three (present-to-camera, trophy-lift overhead,
cheek-hug) were critiqued hard and each refined twice before a winner was
picked.

- **Winner — "present it to the viewer" (refined): 48/50**
  (10 on-subject, 10 comedic timing, 10 charm, 9 clarity, 9 craft).
  Refinement fixed its two flaws: the loaf was lowered to chest height so
  the face stays fully visible above it, and tilted diagonally with one
  bulging end and one drooping end so the lopsidedness reads instantly
  instead of being foreshortened away. Flour handprint, askew hat and
  puffed-up posture were added to sell earnest pride.
- **Runner-up — "trophy lift overhead" (refined): 46/50**
  (10, 9, 9, 9, 9). Funny, but even after lowering and offsetting the loaf,
  the raised arms merge with the loaf's silhouette and the proud face
  competes with the bread instead of reacting to it.
- Third — "cheek-hug" (refined): 44/50. Maximum charm, but the loaf reads
  partly as a pillow and "proudly holding" is weaker than presenting.

The winner beat the runner-up on comedic timing and charm: presenting the
loaf straight at the viewer makes the audience the person being shown the
bread, so the pride-versus-crooked-loaf gag needs no decoding, and the
robot's delighted face sits clear of the loaf as the punchline's reaction.

## How it runs

`main.py` validates the bundled `entry-image.png` against the competition
gate — PNG signature, IHDR dimensions of exactly 1024×1024, a whole-file
IEND trailer, and the 1 MiB (1,048,576-byte) cap — then copies it to
`/output/entry.png`, creating `/output` if needed. No network, no
dependencies beyond the Python standard library.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE). Copyright 2026 velpro462.

---

Entered on [make.fun](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef).
