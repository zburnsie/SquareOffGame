# Square Off

A party trivia game for the TV. Everyone gets a square and a category. Players duel their neighbors on dueling clocks; the loser's squares go to the winner. Last one standing owns the board.

## Run it

It's a static site with no build step: open `index.html` through any web server, or deploy the folder to Vercel (framework preset: **Other**, no build command, output directory: root).

Locally: `python3 -m http.server` in this folder, then open http://localhost:8000.

## How it's put together

- `index.html` — the whole game (setup, board, duels, scoring).
- `photos/index.json` — the photo categories and their answers; `photos/ph-*.json` — each category's photos as data URIs.
- `photos/thumbs.json` — the example picture on each category picker tile (`python3 tools/make_thumbs.py` rebuilds it; choose the example in `PICKS`).
- `states.json` — outlines for State Capitals; `world.json` — world map for Geography (target country highlighted among its neighbors).
- `tools/` — scripts used to download, merge and pack photos (`pack_photos.py` rebuilds `photos/` from a folder of `Category/Answer.jpg` files).

## Phone remote

On the board screen, press **Phone remote** and scan the QR code with the host's phone. The phone shows each clue with its answer and has big **Correct**, **Pass** (−3 seconds and a new clue), **Skip** and **Pause** buttons, plus all the board controls. It reaches the TV two ways at once: directly through PeerJS, and through two public message relays. The phone checks in every 2 seconds and replaces any route that stops answering, so it recovers on its own after sleeping or sitting idle between rounds. The status says **Connected** when the direct route is working and **Connected · relay** when the relay is carrying it. The TV sends the next clue ahead of time, so the phone shows the next answer the moment the host taps. The remote works on the deployed site, not inside the Claude preview.

## On the TV

Clicking **Start the game** switches to full screen (turn this off in setup). **F** toggles full screen at any time. Everything scales up for a TV: pick Normal, Big, Bigger or Huge under Screen size in setup (it applies right away on every screen), or press **+** / **-** at any time. While a phone remote is connected, the host buttons are hidden from the TV. Leaving full screen during a duel pauses it.

Keyboard controls on the TV during a duel: **Space** correct, **P** pass, **S** skip clue, **A** show answer to host, **R** play a sound clue again, **M** music on/off, **Esc** pause.

Sound categories (like Name That Language) play a short clip when each clue comes up. The duel music turns down while the clip plays, and the phone remote has a Play sound again button. Sound packs live in `photos/` next to the photo packs, marked `"kind":"audio"` in `photos/index.json`.

Sound and AirPlay: browsers only allow sound after someone clicks or presses a key on the TV page, and switching the sound output (to AirPlay, for example) can pause it. If that happens, a yellow **Sound is paused** bar appears on the TV; one click or key press on the laptop turns sound back on. Taps on the phone can't do this. Start AirPlay before opening the game, and on a Mac check that Control Center > Sound is set to the Apple TV.

Duel music is an original chiptune loop generated live with the Web Audio API (no audio files). It speeds up when the player on the clock drops under 10 seconds.
