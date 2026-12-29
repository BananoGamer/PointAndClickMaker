# Point-and-Click Script Language

This document describes the syntax currently accepted by the script validator and game runner in `interpreter.py`.

## Running the app

Install the dependency and start the Pygame window:

```text
pip install -r requirements.txt
python interpreter.py
```

The **Script** tab starts with the playable [Clockwork Observatory example](./clockwork_observatory.pac). Click **Validate** to check a script. Use **Sprites** and **Scene** for previews, or **Run** to play it. Previews and Run require a valid script; **Restart** resets a game.

UI colors and the sprite editor's default/palette choices are centralized in `colors.py`. Font settings are in `fonts.py`, and app labels, prompts, and messages are in `texts.py`.

The script textbox supports clicking or dragging to position/select text; arrow keys, up/down movement, Home/End, and Ctrl+Arrow word movement; Shift navigation to extend a selection; and Ctrl+A/C/X/V/Z/Y for select all, copy, cut, paste, undo, and redo. Tab inserts four spaces. The mouse wheel scrolls the textbox.
The script textbox colorizes `thing`, `sprite`, and `check` declarations, names, attributes, and `.click` headings.

## General rules

- Names are case-sensitive and must start with a letter or `_`; later characters may also be digits.
- Put comments after `#`. The rest of that line is ignored.
- Blank lines are allowed.
- Indent statements inside click and membership blocks. The validator accepts leading spaces or tabs.
- Declare both screen dimensions before things, lists, checks, or other statements.
- Referenced things, lists, and checks must already have been declared.

## Screen dimensions

Declare each dimension once at the beginning of the script. Values must be positive integers.

```text
screen.x = 800
screen.y = 600
```

## Things

Declare a thing with its visibility, found state, and position. All four properties are required; their order may vary.

```text
thing key: show:true, found:false, x:10, y:20
```

Supported properties:

| Property | Accepted value |
| --- | --- |
| `show` | `true` or `false` |
| `found` | `true` or `false` |
| `x` | Integer |
| `y` | Integer |

Change a thing's properties with a separate statement:

```text
key.show: true
key.found: false
key.x: 40
key.y: 25
```

## Sprites

Declare a sprite with its width and height, followed by a bracketed pixel grid. Commas separate rows; spaces separate pixels within each row. Each pixel is a color index: `0` is black, while values `1` through `255` sweep around a vivid rainbow palette. The app maps the number to a hue with full saturation and brightness, so values move through red, yellow, green, cyan, blue, and magenta. Values near `1` and `255` are both red.

```text
sprite s_door: (4,4) [255 0 0 255, 0 0 0 0, 255 0 0 255, 0 255 255 0]
```

The example has four rows, each with four pixels. A sprite must have exactly the declared number of rows and columns; each value must be an integer from 0 to 255.

Attach a declared sprite to a declared thing:

```text
door.sprite: s_door
```

The **Sprites** tab displays every declared sprite. Click **Draw sprite** to open the pixel editor: enter a name and width/height (each from 1 to 32), choose a palette color, and click or drag on the grid to paint. Right-click paints pixel value `0`. The generated declaration appears beside the grid; click **Copy code** and paste it into the **Script** tab. Press Esc to return to the sprite gallery.

The **Scene** tab draws assigned sprites for things with `show:true`, positioned using the scene dimensions and each thing's `x` and `y`.

## Checks

Declare a check with its initial boolean state:

```text
check c_door.false
```

Set a declared check to either state with its name:

```text
c_door.true
c_door.false
```

## Lists and inventory

Declare a list with zero or more initial things:

```text
list clues: key, lever
list empty_list:
```

`inventory` is a built-in list and does not need a declaration. Add one or more things to a list with `.found`:

```text
inventory.found: key
clues.found: key, lever
```

## Click actions

Use an indented block to describe statements associated with clicking a thing:

```text
key.click:
    key.found: true
    inventory.found: key
    key.show: false
```

The validator requires at least one indented statement in a click block. During play, clicking a visible thing runs its click actions. Clicking and adding an item to inventory do not automatically change the thing's `found` state; set it explicitly in the actions.

## Membership conditions

Use `thing in list:` to start a block whose statements are intended to apply when that thing belongs to the list:

```text
key in clues:
    door.show: true
```

The list may be a declared list or the built-in `inventory`. When the condition changes from false to true, its indented actions run. For example, adding `key` to the inventory can reveal a hidden lens:

```text
key in inventory:
    lens.show: true
```

## Dependency arrows

An arrow connects one or more prerequisite things to a target. A list member can be written as `list_name.thing_name`.

```text
key -> door
inventory.key -> door
key and lever -> c_door.true
```

An unqualified thing source requires that thing's `found` state to be true. A list-qualified source, such as `inventory.key`, requires that item to be in the list. An object target is gated: it can only be clicked after its source requirement is met. An arrow does not change the target's `show` property; reveal hidden things with a membership block or click action. Multiple sources on one arrow are all required; separate arrows to the same target are alternatives. A check target must end in `.true`; its value is true when any arrow rule for that check is satisfied.

## Playable puzzle example

The [Clockwork Observatory script](./clockwork_observatory.pac) is preloaded in the **Script** tab. In the **Run** tab, collect the note and lever to reveal the key and dial, then collect the lens revealed by the key and the passcode revealed by the dial. The door reports any missing requirements when clicked and opens after the key, lens, passcode, and lever are in inventory. The `c_aligned` check reflects whether the key and lever have both been found. Setting `c_won` to true marks the puzzle complete. Use **Restart** to play again.

Run executes property changes, inventory/list additions, click actions, membership blocks, and dependency rules. Membership-block actions run each time their condition changes from false to true. Only visible things with sprites can be clicked. The scene preview shows initial `show` and position values; Run applies initialization and interactions. Nested blocks are not supported.
