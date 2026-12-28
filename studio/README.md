# The profile studio

This folder draws the pictures in `assets/`. It needs Python 3 and Node.

```
bash studio/build.sh
```

| File | What it draws |
| --- | --- |
| `building.py` | the apartment block with one tool in every window, for laptop and phone |
| `icons.py` | the 28 tools and the small move each one makes |
| `cards.py` | the intro, the buttons, the project cards and the pull request cards |
| `nk_card.py` | the NK Real Estate card, from the real 3D frames of that website |
| `lettering.py` | turns text into shapes, because GitHub blocks web fonts inside pictures |

To change a text, change it in `cards.py` and run the line above. After a change, raise `?v=1` to `?v=2` in the main `README.md`, so that GitHub shows the new picture at once. `sleepy-smoker.gif` is not made here and is never touched.

## Thanks

Icons: [gilbarbara/logos](https://github.com/gilbarbara/logos) (CC0), [Devicon](https://github.com/devicons/devicon) (MIT, © 2015 konpa), [Simple Icons](https://github.com/simple-icons/simple-icons) (CC0) and [Skill Icons](https://github.com/tandpfun/skill-icons) (MIT). The logos belong to their owners. Letters: [Recursive](https://github.com/arrowtype/recursive) (SIL Open Font License 1.1).
