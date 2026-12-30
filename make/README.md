# How the profile page is made
Python draws every picture here. Nothing on the page is loaded from a third-party service.

With [Curavista](https://github.com/shivani-sreejith-work/curavista) cloned next to this folder:
```
pip install pandas fonttools brotli
for f in banner cards stack game page; do python make/$f.py ../curavista; done
```
| File | Job |
|---|---|
| `kit.py` | Colours, glow, and words drawn as shapes |
| `banner.py` | The name over last winter's flu, one line for each state |
| `cards.py` | The cards and the round buttons |
| `stack.py` | The tool tiles |
| `game.py` | The guessing game and the 3D model |
| `page.py` | Writes the README and all its links |

Fonts: Marcellus and Figtree (SIL Open Font License). Some tool logos: [Simple Icons](https://simpleicons.org). Logos belong to their owners.
