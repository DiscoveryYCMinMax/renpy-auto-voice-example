# Ren'Py voice acting example with `config.auto_voice`

Add voice acting to a fresh Ren'Py project with four recorded lines and one setting. Ren'Py's automatic voice feature plays the WAV that matches each dialogue ID.

**[Hear the four lines in your browser](https://cuekiln.ifora.space/renpy-auto-voice/)** · [Download CueKiln-RenPy.zip](https://cuekiln.ifora.space/CueKiln-RenPy.zip)

**Starting with one long voiceover recording?** [Recreate `shop_01.wav` from take 09](https://cuekiln.ifora.space/try/#shop-09). In desktop Chrome, listen to the selected take, choose **Keep & export** and confirm. CueKiln's free trial includes three clips in the ZIP. All four finished WAVs are in this repository.

## Run it in a new project

1. Create an empty project with the Ren'Py launcher. Keep your existing game untouched.
2. In the new project, replace the generated `game/script.rpy` with [the example script](game/script.rpy). Copy [the voice folder](game/voice) into `game/` alongside it. Keep the other generated files in place.
3. Launch the project and choose **Start**. The first line should sound like “Looking to buy something?”

The example runs locally. You only need Ren'Py. The included [dialogue.tab](dialogue.tab) is a reference export for checking names and preparing recording sessions.

## How the filenames work

```renpy
define config.auto_voice = "voice/{id}.wav"
```

When Ren'Py encounters `merchant "Looking to buy something?" id shop_01`, it looks for `game/voice/shop_01.wav`. The explicit ID keeps the filename stable even if you edit that line.

The actor read each line five times. Of the four takes we kept, the second line comes first in the recording. Numbering those cuts in order would swap the first two lines in the game.

| Dialogue | Take | Seconds in the recording | File named by ID |
| --- | ---: | ---: | --- |
| Looking to buy something? | 09 | 17.960–19.621 | [shop_01.wav](game/voice/shop_01.wav) |
| How can I help you? | 06 | 11.990–13.420 | [shop_02.wav](game/voice/shop_02.wav) |
| Let's trade. | 11 | 23.690–24.940 | [shop_03.wav](game/voice/shop_03.wav) |
| Take a look around. | 16 | 34.877–36.133 | [shop_04.wav](game/voice/shop_04.wav) |

To try another reading, [compare all 20 takes](https://cuekiln.ifora.space/try/#retakes). Keep the same filename when you replace a performance. The script stays unchanged.

## All four files exist. Why does the wrong line play?

Try this in an empty folder outside the game. Leave the originals in place.

1. Copy all four WAVs from [game/voice](game/voice) to the empty folder.
2. In that folder, rename `shop_01.wav` to `temp.wav`, then `shop_02.wav` to `shop_01.wav`, then `temp.wav` to `shop_02.wav`.
3. Compare all four names with [dialogue.tab](dialogue.tab). Every ID has a file.
4. Play the new `shop_01.wav`. It says “How can I help you?” where the script expects “Looking to buy something?”

Both versions passed the Ren'Py 8.6.2 script check and produced identical dialogue sheets. The engine opened the reversed recordings for the first two IDs. You can [hear the swap in your browser](https://cuekiln.ifora.space/renpy-auto-voice/#wrong-line) or compare the four copies with the sheet using **Check my WAVs**. Confirm by ear before changing a game.

## Which voice lines need recording again?

Try a rewrite in the new project. Keep this repository’s [original dialogue.tab](dialogue.tab) for comparison. Change just the second line in `game/script.rpy` to

```renpy
    merchant "What can I show you?" id shop_02
```

Start the scene. The text has changed, but you’ll still hear “How can I help you?” All four voice files have the expected names.

1. Choose **Extract Dialogue → Tab-delimited Spreadsheet** in the launcher to get the revised `dialogue.tab`.
2. In the [voice checker](https://cuekiln.ifora.space/renpy-voice-checker/#vr-revisions), select the revised sheet and all four WAVs. Set **Expected filename** to `{id}.wav`. All four match.
3. Select the original sheet as **Earlier dialogue.tab**. Only `shop_02` needs review. **Recording CSV · 1 line** saves the new words and ID for the actor.

Undo the edit to restore the example. For a real pickup, replace `shop_02.wav` with the new reading.

## Why is a repeated line silent the second time?

Identical words can have two dialogue IDs. In a fresh copy of the example, replace just the last dialogue statement with this line.

```renpy
    merchant "Looking to buy something?" id shop_return
```

Start the scene. The first greeting uses `shop_01.wav`. The last line now needs `shop_return.wav`, so the old `shop_04.wav` cannot fill that slot.

1. Use **Extract Dialogue** again. Search for the greeting and compare the two **Identifier** cells. In the [two-line browser example](https://cuekiln.ifora.space/renpy-voice-checker/#same-line), choose **All lines** to see both rows. That example calls the first ID `shop_first`.
2. In `game/voice/`, **copy** `shop_01.wav` to `shop_return.wav`. Keep the original. Relaunch to hear the greeting twice.
3. Restore `game/script.rpy` and remove the extra copy to return to the four original lines.

For your game, listen in context. A character may need a different delivery the second time.

## A line is silent

- **Every line** — Check the voice volume in Preferences. Confirm the folder is `game/voice/` and the extension matches the setting.
- **One line** — Use **Extract Dialogue** in the launcher. Match the **Identifier** column to the exact filename, including case. **Filename** is the source script path. Watch for hidden double extensions such as `.wav.wav`.
- **After a rewrite** — A generated ID can change when you edit the text. Compare the old and new **Identifier** columns before renaming any audio.

The four IDs, six table columns and WAV paths were checked with Ren'Py 8.6.2. See [Ren'Py's automatic voice documentation](https://www.renpy.org/doc/html/voice.html).

## Credits and reuse

[Female merchant voices](https://opengameart.org/content/female-merchant-voices) by **Holly Daniel**, commissioned for Flare and submitted by Clint Bellanger. Audio and adapted dialogue are under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). We selected and cut takes, reordered lines, added IDs and adjusted punctuation. Keep [Credits.txt](Credits.txt) with the material and include attribution and any additional changes when sharing it.

You may use and adapt the example script in personal and commercial projects. Ren'Py is distributed separately. This example is independent of the Ren'Py project.

[CueKiln](https://cuekiln.ifora.space/) by ifora
