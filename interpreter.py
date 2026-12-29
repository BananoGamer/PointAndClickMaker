import colorsys
import re
from dataclasses import dataclass
from pathlib import Path

import pygame

from colors import (
    APP_BACKGROUND,
    BLACK,
    BUTTON_PRIMARY,
    CARD_BACKGROUND,
    CONTROL_BACKGROUND,
    CURSOR,
    ERROR_ACCENT,
    ERROR_TEXT,
    INPUT_BORDER,
    PANEL_BACKGROUND,
    RGB_CHANNEL_MAX_VALUE,
    SCENE_BACKGROUND,
    SCENE_BORDER,
    SCENE_PREVIEW_BACKGROUND,
    SPRITE_COLOR_MAX_VALUE,
    SPRITE_DEFAULT_COLOR_VALUE,
    SPRITE_GRID_BACKGROUND,
    SPRITE_GRID_BORDER,
    SPRITE_PALETTE_BRIGHTNESS,
    SPRITE_PALETTE_SATURATION,
    SPRITE_PALETTE_VALUES,
    SPRITE_PREVIEW_BACKGROUND,
    SPRITE_SWATCH_BORDER,
    SUCCESS_TEXT,
    TEXT_BRIGHT,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    WHITE,
    SCRIPT_ATTRIBUTE,
    SCRIPT_CHECK,
    SCRIPT_CLICK,
    SCRIPT_COMMA,
    SCRIPT_NAME,
    SCRIPT_SPRITE,
    SCRIPT_THING,
)
from fonts import BODY_FONT, LABEL_FONT
from texts import (
    APP_TITLE,
    COMPILE_ARROW_CHECK_ERROR,
    COMPILE_BOOLEAN_PROPERTY_ERROR,
    COMPILE_CHECK_DUPLICATE_ERROR,
    COMPILE_EMPTY_BLOCK_ERROR,
    COMPILE_EXPECTED_STATEMENT,
    COMPILE_FOUND_BOOLEAN_ERROR,
    COMPILE_INDENT_ERROR,
    COMPILE_INTEGER_PROPERTY_ERROR,
    COMPILE_LINE_ERROR,
    COMPILE_LIST_DUPLICATE_ERROR,
    COMPILE_MISSING_PROPERTIES_ERROR,
    COMPILE_MISSING_SCREEN_ERROR,
    COMPILE_PROPERTY_DUPLICATE_ERROR,
    COMPILE_PROPERTY_INVALID_ERROR,
    COMPILE_SCREEN_DUPLICATE_ERROR,
    COMPILE_SCREEN_ORDER_ERROR,
    COMPILE_SCREEN_POSITIVE_ERROR,
    COMPILE_SCREEN_REQUIRED_ERROR,
    COMPILE_SPRITE_DUPLICATE_ERROR,
    COMPILE_SPRITE_EXPECTED_ERROR,
    COMPILE_SPRITE_PIXEL_ERROR,
    COMPILE_SPRITE_ROW_WIDTH_ERROR,
    COMPILE_SPRITE_ROWS_ERROR,
    COMPILE_SPRITE_SIZE_ERROR,
    COMPILE_THING_DUPLICATE_ERROR,
    COMPILE_UNKNOWN_CHECK,
    COMPILE_UNKNOWN_LIST,
    COMPILE_UNKNOWN_SPRITE,
    COMPILE_UNKNOWN_THING,
    GAME_ADDED_MESSAGE,
    GAME_INITIAL_MESSAGE,
    GAME_INSPECT_MESSAGE,
    GAME_INTERACT_MESSAGE,
    GAME_LOCKED_MESSAGE,
    GAME_NOTHING_MESSAGE,
    GAME_WON_MESSAGE,
    INVALID_THING_PROPERTY,
    SPRITE_DECLARATION_NAME_ERROR,
    SPRITE_DECLARATION_RECTANGLE_ERROR,
    SPRITE_DECLARATION_VALUE_ERROR,
    TAB_RUN,
    TAB_SCENE,
    TAB_SCRIPT,
    TAB_SPRITES,
    UI_BACK_TO_SPRITES,
    UI_CLIPBOARD_ERROR,
    UI_COMPILE,
    UI_COMPILE_ERRORS,
    UI_COPY_CODE,
    UI_DEFAULT_SPRITE_DIMENSION,
    UI_DEFAULT_SPRITE_NAME,
    UI_DRAW_SPRITE,
    UI_EMPTY_VALUE,
    UI_FIX_SCRIPT,
    UI_GENERATED_CODE,
    UI_INITIAL_OUTPUT,
    UI_INVALID_DIMENSIONS,
    UI_INVALID_SPRITE_CODE,
    UI_INVALID_SPRITE_DIMENSIONS,
    UI_INVALID_SPRITE_FORM,
    UI_LANGUAGE_OUTPUT_HEADER,
    UI_LANGUAGE_REFERENCE,
    UI_NONE_VALUE,
    UI_NO_SPRITES,
    UI_NO_SYNTAX_ERRORS,
    UI_PALETTE_INSTRUCTIONS,
    UI_PARSER_OUTPUT_HEADER,
    UI_PREVIEW_ERROR,
    UI_RESTART,
    UI_RUN_INSTRUCTIONS,
    UI_SCENE_PREVIEW_TITLE,
    UI_SPRITE_COPIED,
    UI_SPRITE_COPIED_PREFIX,
    UI_SPRITE_CARD_TITLE,
    UI_SPRITE_HEIGHT_LABEL,
    UI_SPRITE_NAME_LABEL,
    UI_SPRITE_PREVIEW_TITLE,
    UI_SPRITE_WIDTH_LABEL,
    UI_VALID_EXAMPLE_OUTPUT,
)


NAME = r"[A-Za-z_][A-Za-z0-9_]*"
LANGUAGE_REFERENCE = Path(__file__).with_name("LANGUAGE.md").read_text(encoding="utf-8")
EXAMPLE_SCRIPT = """screen.x = 160
screen.y = 100

thing note: show:true, found:false, x:12, y:12
thing lever: show:true, found:false, x:48, y:12
thing key: show:false, found:false, x:88, y:12
thing lens: show:false, found:false, x:120, y:12
thing dial: show:false, found:false, x:48, y:65
thing passcode: show:false, found:false, x:88, y:65
thing door: show:true, found:false, x:128, y:65

sprite s_note: (8,8) [0 0 220 220 220 220 0 0, 0 220 220 220 220 220 220 0, 220 220 0 0 220 0 0 220, 220 220 220 220 220 220 220 220, 220 220 0 220 220 220 0 220, 220 220 220 220 220 220 220 220, 220 220 0 0 220 0 0 220, 0 0 220 220 220 220 0 0]
sprite s_lever: (8,8) [0 0 0 210 210 0 0 0, 0 0 0 210 210 0 0 0, 0 0 0 210 210 0 0 0, 0 0 0 210 210 0 0 0, 0 0 0 210 210 0 0 0, 0 0 210 210 0 0 0 0, 0 210 210 0 0 0 0 0, 210 210 0 0 0 0 0 0]
sprite s_key: (8,8) [0 0 180 180 0 0 0 0, 0 180 0 0 180 0 0 0, 180 0 0 0 0 180 0 0, 0 180 0 0 180 0 180 0, 0 0 180 180 0 0 180 0, 0 0 0 0 0 180 180 0, 0 0 0 0 0 180 0 0, 0 0 0 0 0 0 0 0]
sprite s_lens: (8,8) [0 0 0 220 220 0 0 0, 0 0 220 0 0 220 0 0, 0 220 0 0 0 0 220 0, 220 0 0 0 0 0 0 220, 220 0 0 0 0 0 0 220, 0 220 0 0 0 0 220 0, 0 0 220 0 0 220 0 0, 0 0 0 220 220 0 0 0]
sprite s_dial: (8,8) [0 0 150 150 150 150 0 0, 0 150 220 220 220 220 150 0, 150 220 0 0 0 0 220 150, 150 220 0 255 255 0 220 150, 150 220 0 255 255 0 220 150, 150 220 0 0 0 0 220 150, 0 150 220 220 220 220 150 0, 0 0 150 150 150 150 0 0]
sprite s_passcode: (8,8) [0 240 240 240 240 240 240 0, 240 240 0 0 240 0 0 240, 240 240 0 0 240 0 0 240, 240 240 240 240 240 240 240 240, 240 240 0 0 0 0 240 240, 240 240 0 0 0 0 240 240, 240 240 0 0 0 0 240 240, 0 240 240 240 240 240 240 0]
sprite s_door: (8,8) [0 90 90 90 90 90 90 0, 0 90 0 0 0 0 90 0, 0 90 180 180 180 180 90 0, 0 90 180 0 0 180 90 0, 0 90 180 0 255 180 90 0, 0 90 180 0 180 180 90 0, 0 90 180 180 180 180 90 0, 0 90 90 90 90 90 90 0]

note.sprite: s_note
lever.sprite: s_lever
key.sprite: s_key
lens.sprite: s_lens
dial.sprite: s_dial
passcode.sprite: s_passcode
door.sprite: s_door

check c_aligned.false
check c_won.false

note.click:
    note.found: true
    inventory.found: note
    note.show: false

lever.click:
    lever.found: true
    inventory.found: lever
    lever.show: false

key.click:
    key.found: true
    inventory.found: key
    key.show: false

lens.click:
    lens.found: true
    inventory.found: lens
    lens.show: false

dial.click:
    dial.found: true
    inventory.found: dial
    dial.show: false

passcode.click:
    passcode.found: true
    inventory.found: passcode
    passcode.show: false

door.click:
    door.found: true
    door.show: false
    c_won.true

note in inventory:
    key.show: true

lever in inventory:
    dial.show: true

key in inventory:
    lens.show: true

dial in inventory:
    passcode.show: true

key and lever -> c_aligned.true
inventory.key and inventory.lens and inventory.passcode and inventory.lever -> door"""
SPRITE_DECLARATION = rf"sprite\s+({NAME}):\s*\((\d+)\s*,\s*(\d+)\)\s*\[(.*)\]"


def _sprite_pixel_color(value: int) -> tuple[int, int, int]:
    if value == 0:
        return BLACK
    red, green, blue = colorsys.hsv_to_rgb(
        (value - 1) / SPRITE_COLOR_MAX_VALUE,
        SPRITE_PALETTE_SATURATION,
        SPRITE_PALETTE_BRIGHTNESS,
    )
    return (
        round(red * RGB_CHANNEL_MAX_VALUE),
        round(green * RGB_CHANNEL_MAX_VALUE),
        round(blue * RGB_CHANNEL_MAX_VALUE),
    )


def format_sprite_declaration(name: str, pixels: list[list[int]]) -> str:
    if not re.fullmatch(NAME, name):
        raise ValueError(SPRITE_DECLARATION_NAME_ERROR)
    if not pixels or not pixels[0] or any(len(row) != len(pixels[0]) for row in pixels):
        raise ValueError(SPRITE_DECLARATION_RECTANGLE_ERROR)
    if any(not 0 <= value <= SPRITE_COLOR_MAX_VALUE for row in pixels for value in row):
        raise ValueError(
            SPRITE_DECLARATION_VALUE_ERROR.format(maximum=SPRITE_COLOR_MAX_VALUE)
        )
    width, height = len(pixels[0]), len(pixels)
    rows = ", ".join(" ".join(str(value) for value in row) for row in pixels)
    return f"sprite {name}: ({width},{height}) [{rows}]"


def resize_sprite_pixels(pixels: list[list[int]], width: int, height: int) -> list[list[int]]:
    return [
        [
            pixels[y][x] if y < len(pixels) and x < len(pixels[y]) else 0
            for x in range(width)
        ]
        for y in range(height)
    ]


@dataclass
class Thing:
    show: bool
    found: bool
    x: int
    y: int
    sprite: str | None = None


@dataclass
class Scene:
    width: int
    height: int
    things: dict[str, Thing]
    sprites: dict[str, pygame.Surface]
    lists: dict[str, set[str]]
    checks: dict[str, bool]
    click_actions: dict[str, list[str]]
    membership_blocks: list["MembershipBlock"]
    dependencies: list["Dependency"]
    initial_actions: list[str]


@dataclass
class MembershipBlock:
    thing: str
    list_name: str
    actions: list[str]
    active: bool = False


@dataclass
class Dependency:
    sources: list[str]
    target: str
    is_check: bool


def _compile_statement(
    statement: str, things: set[str], checks: set[str], lists: set[str], sprites: set[str]
) -> str | None:
    match = re.fullmatch(rf"({NAME})\.found:\s*(.+)", statement)
    if match:
        list_name, values = match.groups()
        if list_name in things:
            if values in ("true", "false"):
                return None
            if list_name not in lists:
                return COMPILE_FOUND_BOOLEAN_ERROR
        if list_name not in lists:
                return COMPILE_UNKNOWN_LIST.format(name=list_name)
        names = [name.strip() for name in values.split(",")]
        for name in names:
            if not re.fullmatch(NAME, name) or name not in things:
                return COMPILE_UNKNOWN_THING.format(name=name)
        return None

    match = re.fullmatch(rf"({NAME})\.(true|false)", statement)
    if match:
        return (
            None
            if match.group(1) in checks
            else COMPILE_UNKNOWN_CHECK.format(name=match.group(1))
        )

    match = re.fullmatch(rf"({NAME})\.sprite:\s*({NAME})", statement)
    if match:
        thing, sprite = match.groups()
        if thing not in things:
            return COMPILE_UNKNOWN_THING.format(name=thing)
        if sprite not in sprites:
            return COMPILE_UNKNOWN_SPRITE.format(name=sprite)
        return None

    match = re.fullmatch(rf"({NAME})\.(show|found|x|y):\s*(.+)", statement)
    if match:
        thing, prop, value = match.groups()
        if thing not in things:
            return COMPILE_UNKNOWN_THING.format(name=thing)
        if prop in ("show", "found") and value not in ("true", "false"):
            return COMPILE_BOOLEAN_PROPERTY_ERROR.format(property=prop)
        if prop in ("x", "y") and not re.fullmatch(r"-?\d+", value):
            return COMPILE_INTEGER_PROPERTY_ERROR.format(property=prop)
        return None

    match = re.fullmatch(rf"(.+?)\s*->\s*({NAME}(?:\.(?:true|false))?)", statement)
    if match:
        sources_text, target = match.groups()
        sources = [source.strip() for source in re.split(r"\s+and\s+", sources_text)]
        for source in sources:
            list_item = re.fullmatch(rf"({NAME})\.({NAME})", source)
            if list_item:
                list_name, name = list_item.groups()
                if list_name not in lists:
                    return COMPILE_UNKNOWN_LIST.format(name=list_name)
            else:
                name = source
            if not re.fullmatch(NAME, name) or name not in things:
                return COMPILE_UNKNOWN_THING.format(name=name)
        if "." in target:
            check, state = target.split(".", 1)
            if check not in checks:
                return COMPILE_UNKNOWN_CHECK.format(name=check)
            if state != "true":
                return COMPILE_ARROW_CHECK_ERROR
        elif target not in things:
            return COMPILE_UNKNOWN_THING.format(name=target)
        return None

    return COMPILE_EXPECTED_STATEMENT


def compile_script(script: str) -> list[str]:
    errors: list[str] = []
    things: set[str] = set()
    checks: set[str] = set()
    sprites: set[str] = set()
    lists = {"inventory"}
    screen_values: set[str] = set()
    saw_non_screen = False
    block_kind: str | None = None
    block_line = 0
    block_actions = 0

    def error(line_number: int, message: str) -> None:
        errors.append(COMPILE_LINE_ERROR.format(line=line_number, message=message))

    for line_number, raw_line in enumerate(script.splitlines(), start=1):
        uncommented = raw_line.split("#", 1)[0].rstrip()
        if not uncommented.strip():
            continue

        indentation = len(uncommented) - len(uncommented.lstrip())
        statement = uncommented.strip()
        if indentation:
            if block_kind is None:
                error(line_number, COMPILE_INDENT_ERROR)
            else:
                message = _compile_statement(statement, things, checks, lists, sprites)
                if message:
                    error(line_number, message)
                block_actions += 1
            continue

        if block_kind is not None and block_actions == 0:
            error(block_line, COMPILE_EMPTY_BLOCK_ERROR)
        block_kind = None
        block_actions = 0

        match = re.fullmatch(r"screen\.(x|y)\s*=\s*(\d+)", statement)
        if match:
            axis, value = match.groups()
            if saw_non_screen:
                error(line_number, COMPILE_SCREEN_ORDER_ERROR)
            if axis in screen_values:
                error(line_number, COMPILE_SCREEN_DUPLICATE_ERROR.format(axis=axis))
            if int(value) <= 0:
                error(line_number, COMPILE_SCREEN_POSITIVE_ERROR)
            screen_values.add(axis)
            continue

        if not saw_non_screen and screen_values != {"x", "y"}:
            error(line_number, COMPILE_SCREEN_REQUIRED_ERROR)
        saw_non_screen = True

        match = re.fullmatch(rf"thing\s+({NAME})\s*:\s*(.+)", statement)
        if match:
            name, properties_text = match.groups()
            if name in things:
                error(line_number, COMPILE_THING_DUPLICATE_ERROR.format(name=name))
                continue
            properties: dict[str, str] = {}
            for entry in properties_text.split(","):
                property_match = re.fullmatch(r"\s*(show|found|x|y)\s*:\s*(\S+)\s*", entry)
                if not property_match:
                    error(
                        line_number,
                        COMPILE_PROPERTY_INVALID_ERROR.format(property=entry.strip()),
                    )
                    continue
                prop, value = property_match.groups()
                if prop in properties:
                    error(
                        line_number,
                        COMPILE_PROPERTY_DUPLICATE_ERROR.format(property=prop),
                    )
                    continue
                properties[prop] = value
                if prop in ("show", "found") and value not in ("true", "false"):
                    error(line_number, COMPILE_BOOLEAN_PROPERTY_ERROR.format(property=prop))
                if prop in ("x", "y") and not re.fullmatch(r"-?\d+", value):
                    error(line_number, COMPILE_INTEGER_PROPERTY_ERROR.format(property=prop))
            missing = {"show", "found", "x", "y"} - properties.keys()
            if missing:
                error(
                    line_number,
                    COMPILE_MISSING_PROPERTIES_ERROR.format(
                        properties=", ".join(sorted(missing))
                    ),
                )
            things.add(name)
            continue

        if statement.startswith("sprite "):
            match = re.fullmatch(SPRITE_DECLARATION, statement)
            if not match:
                error(line_number, COMPILE_SPRITE_EXPECTED_ERROR)
                continue
            name, width_text, height_text, pixels_text = match.groups()
            width, height = int(width_text), int(height_text)
            valid = True
            if name in sprites:
                error(line_number, COMPILE_SPRITE_DUPLICATE_ERROR.format(name=name))
                valid = False
            if width <= 0 or height <= 0:
                error(line_number, COMPILE_SPRITE_SIZE_ERROR)
                valid = False

            rows = [row.split() for row in pixels_text.split(",")]
            if len(rows) != height:
                error(line_number, COMPILE_SPRITE_ROWS_ERROR.format(rows=height))
                valid = False
            for row in rows:
                if len(row) != width:
                    error(line_number, COMPILE_SPRITE_ROW_WIDTH_ERROR.format(width=width))
                    valid = False
                for pixel in row:
                    if not re.fullmatch(r"\d+", pixel) or not 0 <= int(pixel) <= 255:
                        error(
                            line_number,
                            COMPILE_SPRITE_PIXEL_ERROR.format(
                                maximum=SPRITE_COLOR_MAX_VALUE
                            ),
                        )
                        valid = False
            if valid:
                sprites.add(name)
            continue

        match = re.fullmatch(rf"list\s+({NAME})\s*:\s*(.*)", statement)
        if match:
            name, values = match.groups()
            if name in lists:
                error(line_number, COMPILE_LIST_DUPLICATE_ERROR.format(name=name))
                continue
            lists.add(name)
            if values.strip():
                for item in values.split(","):
                    thing_name = item.strip()
                    if not re.fullmatch(NAME, thing_name) or thing_name not in things:
                        error(line_number, COMPILE_UNKNOWN_THING.format(name=thing_name))
            continue

        match = re.fullmatch(rf"check\s+({NAME})\.(true|false)", statement)
        if match:
            name, _ = match.groups()
            if name in checks:
                error(line_number, COMPILE_CHECK_DUPLICATE_ERROR.format(name=name))
            checks.add(name)
            continue

        match = re.fullmatch(rf"({NAME})\.click:", statement)
        if match:
            thing = match.group(1)
            if thing not in things:
                error(line_number, COMPILE_UNKNOWN_THING.format(name=thing))
            block_kind = "click"
            block_line = line_number
            continue

        match = re.fullmatch(rf"({NAME})\s+in\s+({NAME}):", statement)
        if match:
            thing, list_name = match.groups()
            if thing not in things:
                error(line_number, COMPILE_UNKNOWN_THING.format(name=thing))
            if list_name not in lists:
                error(line_number, COMPILE_UNKNOWN_LIST.format(name=list_name))
            block_kind = "membership"
            block_line = line_number
            continue

        message = _compile_statement(statement, things, checks, lists, sprites)
        if message:
            error(line_number, message)

    if block_kind is not None and block_actions == 0:
        error(block_line, COMPILE_EMPTY_BLOCK_ERROR)
    if screen_values != {"x", "y"}:
        missing = {"x", "y"} - screen_values
        errors.append(
            COMPILE_MISSING_SCREEN_ERROR.format(
                dimensions=", ".join(f"screen.{axis}" for axis in sorted(missing))
            )
        )
    return errors


def build_scene(script: str) -> Scene:
    width = 0
    height = 0
    things: dict[str, Thing] = {}
    sprites: dict[str, pygame.Surface] = {}
    lists: dict[str, set[str]] = {"inventory": set()}
    checks: dict[str, bool] = {}
    click_actions: dict[str, list[str]] = {}
    membership_blocks: list[MembershipBlock] = []
    dependencies: list[Dependency] = []
    initial_actions: list[str] = []
    active_block: tuple[str, str] | None = None

    for raw_line in script.splitlines():
        uncommented = raw_line.split("#", 1)[0].rstrip()
        if not uncommented.strip():
            continue
        indentation = len(uncommented) - len(uncommented.lstrip())
        statement = uncommented.strip()
        if indentation:
            if active_block is not None:
                block_kind, target = active_block
                if block_kind == "click":
                    click_actions[target].append(statement)
                else:
                    membership_blocks[int(target)].actions.append(statement)
            continue
        active_block = None

        match = re.fullmatch(r"screen\.x\s*=\s*(\d+)", statement)
        if match:
            width = int(match.group(1))
            continue
        match = re.fullmatch(r"screen\.y\s*=\s*(\d+)", statement)
        if match:
            height = int(match.group(1))
            continue

        match = re.fullmatch(rf"thing\s+({NAME})\s*:\s*(.+)", statement)
        if match:
            name, values = match.groups()
            properties: dict[str, str] = {}
            for entry in values.split(","):
                property_match = re.fullmatch(r"\s*(show|found|x|y)\s*:\s*(\S+)\s*", entry)
                if property_match is None:
                    raise ValueError(
                        INVALID_THING_PROPERTY.format(property=entry.strip())
                    )
                prop, value = property_match.groups()
                if prop is None or value is None:
                    raise ValueError(
                        INVALID_THING_PROPERTY.format(property=entry.strip())
                    )
                properties[prop] = value
            things[name] = Thing(
                show=properties["show"] == "true",
                found=properties["found"] == "true",
                x=int(properties["x"]),
                y=int(properties["y"]),
            )
            continue

        match = re.fullmatch(SPRITE_DECLARATION, statement)
        if match:
            name, width_text, height_text, pixels_text = match.groups()
            sprite_width, sprite_height = int(width_text), int(height_text)
            rows = [[int(pixel) for pixel in row.split()] for row in pixels_text.split(",")]
            surface = pygame.Surface((sprite_width, sprite_height))
            for y, row in enumerate(rows):
                for x, value in enumerate(row):
                    surface.set_at((x, y), _sprite_pixel_color(value))
            sprites[name] = surface
            continue

        match = re.fullmatch(rf"list\s+({NAME})\s*:\s*(.*)", statement)
        if match:
            name, values = match.groups()
            lists[name] = {item.strip() for item in values.split(",") if item.strip()}
            continue

        match = re.fullmatch(rf"check\s+({NAME})\.(true|false)", statement)
        if match:
            name, value = match.groups()
            checks[name] = value == "true"
            continue

        match = re.fullmatch(rf"({NAME})\.sprite:\s*({NAME})", statement)
        if match:
            thing_name, sprite_name = match.groups()
            things[thing_name].sprite = sprite_name
            continue

        match = re.fullmatch(rf"({NAME})\.click:", statement)
        if match:
            name = match.group(1)
            click_actions[name] = []
            active_block = ("click", name)
            continue

        match = re.fullmatch(rf"({NAME})\s+in\s+({NAME}):", statement)
        if match:
            thing_name, list_name = match.groups()
            membership_blocks.append(MembershipBlock(thing_name, list_name, []))
            active_block = ("membership", str(len(membership_blocks) - 1))
            continue

        match = re.fullmatch(rf"(.+?)\s*->\s*({NAME}(?:\.(?:true|false))?)", statement)
        if match:
            source_text, target_text = match.groups()
            target_parts = target_text.split(".", 1)
            is_check = len(target_parts) == 2
            dependencies.append(
                Dependency(
                    sources=[part.strip() for part in re.split(r"\s+and\s+", source_text)],
                    target=target_parts[0],
                    is_check=is_check,
                )
            )
            continue

        initial_actions.append(statement)

    return Scene(
        width,
        height,
        things,
        sprites,
        lists,
        checks,
        click_actions,
        membership_blocks,
        dependencies,
        initial_actions,
    )


class GameState:
    def __init__(self, scene: Scene) -> None:
        self.scene = scene
        self.message = GAME_INITIAL_MESSAGE
        self.won = False
        self._execute_actions(scene.initial_actions, refresh=False)
        self._refresh_conditions()

    def _source_is_satisfied(self, source: str) -> bool:
        list_item = re.fullmatch(rf"({NAME})\.({NAME})", source)
        if list_item:
            list_name, item = list_item.groups()
            return item in self.scene.lists.get(list_name, set())
        thing = self.scene.things.get(source)
        return thing is not None and thing.found

    def _rule_is_satisfied(self, rule: Dependency) -> bool:
        return all(self._source_is_satisfied(source) for source in rule.sources)

    def _refresh_conditions(self) -> None:
        while True:
            for check_name in self.scene.checks:
                check_rules = [
                    rule
                    for rule in self.scene.dependencies
                    if rule.is_check and rule.target == check_name
                ]
                if check_rules:
                    self.scene.checks[check_name] = any(
                        self._rule_is_satisfied(rule) for rule in check_rules
                    )

            triggered = False
            for block in self.scene.membership_blocks:
                is_member = block.thing in self.scene.lists.get(block.list_name, set())
                if is_member and not block.active:
                    block.active = True
                    self._execute_actions(block.actions, refresh=False)
                    triggered = True
                elif not is_member:
                    block.active = False

            if not triggered:
                break

        self.won = self.scene.checks.get("c_won", False)

    def _execute_statement(self, statement: str) -> None:
        match = re.fullmatch(rf"({NAME})\.found:\s*(.+)", statement)
        if match:
            target, values = match.groups()
            if target in self.scene.things and values in ("true", "false"):
                self.scene.things[target].found = values == "true"
            elif target in self.scene.lists:
                self.scene.lists[target].update(item.strip() for item in values.split(","))
            return

        match = re.fullmatch(rf"({NAME})\.(true|false)", statement)
        if match:
            name, value = match.groups()
            if name in self.scene.checks:
                self.scene.checks[name] = value == "true"
            return

        match = re.fullmatch(rf"({NAME})\.(show|found|x|y):\s*(.+)", statement)
        if match:
            name, prop, value = match.groups()
            thing = self.scene.things[name]
            if prop == "show":
                thing.show = value == "true"
            elif prop == "found":
                thing.found = value == "true"
            elif prop == "x":
                thing.x = int(value)
            else:
                thing.y = int(value)
            return

        match = re.fullmatch(rf"({NAME})\.sprite:\s*({NAME})", statement)
        if match:
            thing_name, sprite_name = match.groups()
            self.scene.things[thing_name].sprite = sprite_name
            return

        match = re.fullmatch(rf"(.+?)\s*->\s*({NAME}(?:\.(?:true|false))?)", statement)
        if match:
            source_text, target_text = match.groups()
            target_parts = target_text.split(".", 1)
            rule = Dependency(
                sources=[part.strip() for part in re.split(r"\s+and\s+", source_text)],
                target=target_parts[0],
                is_check=len(target_parts) == 2,
            )
            if rule not in self.scene.dependencies:
                self.scene.dependencies.append(rule)

    def _execute_actions(self, actions: list[str], refresh: bool = True) -> None:
        for action in actions:
            self._execute_statement(action)
        if refresh:
            self._refresh_conditions()

    def _blocked_requirements(self, target: str) -> list[str]:
        rules = [
            rule
            for rule in self.scene.dependencies
            if not rule.is_check and rule.target == target
        ]
        if not rules:
            return []
        missing_groups = [
            [source for source in rule.sources if not self._source_is_satisfied(source)]
            for rule in rules
        ]
        missing = min(missing_groups, key=len)
        return [
            source.rsplit(".", 1)[-1] if "." in source else source
            for source in missing
        ]

    def click_thing(self, name: str) -> None:
        missing = self._blocked_requirements(name)
        if missing:
            self.message = GAME_LOCKED_MESSAGE.format(items=", ".join(missing))
            return

        before_inventory = self.scene.lists["inventory"].copy()
        actions = self.scene.click_actions.get(name, [])
        self._execute_actions(actions)
        if self.won:
            self.message = GAME_WON_MESSAGE
        else:
            added = self.scene.lists["inventory"] - before_inventory
            if added:
                self.message = GAME_ADDED_MESSAGE.format(items=", ".join(sorted(added)))
            elif actions:
                self.message = GAME_INTERACT_MESSAGE.format(name=name)
            else:
                self.message = GAME_INSPECT_MESSAGE.format(name=name)

    def click_at(self, position: tuple[int, int]) -> None:
        for name, thing in reversed(list(self.scene.things.items())):
            if not thing.show or thing.sprite is None:
                continue
            sprite = self.scene.sprites[thing.sprite]
            if pygame.Rect(thing.x, thing.y, sprite.get_width(), sprite.get_height()).collidepoint(position):
                self.click_thing(name)
                return
        self.message = GAME_NOTHING_MESSAGE


def wrap_lines(text: str, font: pygame.font.Font, width: int) -> list[str]:
    lines: list[str] = []
    for paragraph in text.split("\n"):
        line = ""
        for character in paragraph:
            if line and font.size(line + character)[0] > width:
                lines.append(line)
                line = ""
            line += character
        lines.append(line)
    return lines


def wrap_lines_with_spans(
    text: str, font: pygame.font.Font, width: int
) -> list[tuple[str, int, int]]:
    spans: list[tuple[str, int, int]] = []
    line = ""
    start = 0
    for index, character in enumerate(text):
        if character == "\n":
            spans.append((line, start, index))
            line = ""
            start = index + 1
        elif line and font.size(line + character)[0] > width:
            spans.append((line, start, index))
            line = character
            start = index
        else:
            line += character
    spans.append((line, start, len(text)))
    return spans


def nearest_cursor_index(line: str, start: int, x: int, font: pygame.font.Font) -> int:
    offset = min(
        range(len(line) + 1),
        key=lambda index: abs(font.size(line[:index])[0] - x),
    )
    return start + offset


SCRIPT_ATTRIBUTES = {"show", "found", "x", "y", "sprite"}


def script_syntax_spans(line: str) -> list[tuple[str, tuple[int, int, int]]]:
    comment_start = line.find("#")
    code = line if comment_start < 0 else line[:comment_start]
    comment = "" if comment_start < 0 else line[comment_start:]
    keyword_match = re.match(r"^\s*(thing|sprite|check)\b", code)
    keyword_end = keyword_match.end(1) if keyword_match else -1
    keyword_name = keyword_match.group(1) if keyword_match else ""

    spans: list[tuple[str, tuple[int, int, int]]] = []
    token_pattern = re.compile(r"\.click\b|[A-Za-z_][A-Za-z0-9_]*|,")
    position = 0
    for match in token_pattern.finditer(code):
        if match.start() > position:
            spans.append((code[position:match.start()], TEXT_PRIMARY))

        token = match.group(0)
        if token == ".click":
            color = SCRIPT_CLICK
        elif token == ",":
            color = SCRIPT_COMMA
        elif match.start() == keyword_end - len(keyword_name) and keyword_name:
            color = {
                "thing": SCRIPT_THING,
                "sprite": SCRIPT_SPRITE,
                "check": SCRIPT_CHECK,
            }[keyword_name]
        elif token in SCRIPT_ATTRIBUTES:
            color = SCRIPT_ATTRIBUTE
        elif token in ("true", "false"):
            color = TEXT_PRIMARY
        else:
            color = SCRIPT_NAME

        spans.append((token, color))
        position = match.end()

    if position < len(code):
        spans.append((code[position:], TEXT_PRIMARY))
    if comment:
        spans.append((comment, TEXT_SECONDARY))
    return spans


def draw_script_line(
    screen: pygame.Surface,
    font: pygame.font.Font,
    line: str,
    x: int,
    y: int,
) -> None:
    offset = 0
    for text, color in script_syntax_spans(line):
        if text:
            screen.blit(font.render(text, True, color), (x + offset, y))
            offset += font.size(text)[0]


def draw_text_lines(
    screen: pygame.Surface,
    font: pygame.font.Font,
    text: str,
    x: int,
    y: int,
    width: int,
    rows: int,
    color: tuple[int, int, int],
) -> None:
    for row, line in enumerate(wrap_lines(text, font, width)[:rows]):
        screen.blit(font.render(line, True, color), (x, y + row * font.get_linesize()))


def draw_text_lines_with_scroll(
    screen: pygame.Surface,
    font: pygame.font.Font,
    text: str,
    x: int,
    y: int,
    width: int,
    rows: int,
    scroll: int,
    color: tuple[int, int, int],
) -> int:
    lines = wrap_lines(text, font, width)
    max_scroll = max(0, len(lines) - rows)
    scroll = max(0, min(scroll, max_scroll))
    for row, line in enumerate(lines[scroll:scroll + rows]):
        screen.blit(font.render(line, True, color), (x, y + row * font.get_linesize()))
    return max_scroll


def draw_sprite_gallery(
    screen: pygame.Surface,
    scene: Scene,
    viewport: pygame.Rect,
    font: pygame.font.Font,
    scroll: int,
) -> int:
    screen.blit(font.render(UI_SPRITE_PREVIEW_TITLE, True, TEXT_PRIMARY), (24, 56))
    pygame.draw.rect(screen, PANEL_BACKGROUND, viewport, border_radius=6)
    if not scene.sprites:
        screen.blit(font.render(UI_NO_SPRITES, True, TEXT_SECONDARY), (viewport.x + 16, viewport.y + 16))
        return 0

    columns = 3
    card_width = 300
    card_height = 160
    gap = 12
    row_step = card_height + gap
    visible_rows = max(1, viewport.height // row_step)
    total_rows = (len(scene.sprites) + columns - 1) // columns
    scroll = max(0, min(scroll, total_rows - visible_rows))

    for index, (name, sprite) in enumerate(scene.sprites.items()):
        column = index % columns
        row = index // columns - scroll
        if row < 0 or row >= visible_rows:
            continue
        card = pygame.Rect(
            viewport.x + 12 + column * (card_width + gap),
            viewport.y + 12 + row * row_step,
            card_width,
            card_height,
        )
        pygame.draw.rect(screen, CARD_BACKGROUND, card, border_radius=5)
        screen.blit(
            font.render(
                UI_SPRITE_CARD_TITLE.format(
                    name=name,
                    width=sprite.get_width(),
                    height=sprite.get_height(),
                ),
                True,
                TEXT_PRIMARY,
            ),
            (card.x + 10, card.y + 8),
        )
        image_area = pygame.Rect(card.x + 10, card.y + 36, card.width - 20, card.height - 46)
        pygame.draw.rect(screen, SPRITE_PREVIEW_BACKGROUND, image_area)
        scale = min(
            12,
            image_area.width / sprite.get_width(),
            image_area.height / sprite.get_height(),
        )
        image_size = (
            max(1, int(sprite.get_width() * scale)),
            max(1, int(sprite.get_height() * scale)),
        )
        image = pygame.transform.scale(sprite, image_size)
        image_area.center = card.center
        screen.blit(image, image_area)
    return max(0, total_rows - visible_rows)


def draw_scene_preview(
    screen: pygame.Surface,
    scene: Scene,
    viewport: pygame.Rect,
    font: pygame.font.Font,
) -> None:
    screen.blit(
        font.render(
            UI_SCENE_PREVIEW_TITLE.format(width=scene.width, height=scene.height),
            True,
            TEXT_PRIMARY,
        ),
        (24, 56),
    )
    scale, scene_rect = scene_viewport_transform(scene, viewport)
    pygame.draw.rect(screen, SCENE_PREVIEW_BACKGROUND, scene_rect)
    previous_clip = screen.get_clip()
    screen.set_clip(scene_rect)
    for thing in scene.things.values():
        if not thing.show or thing.sprite is None:
            continue
        sprite = scene.sprites[thing.sprite]
        size = (
            max(1, int(sprite.get_width() * scale)),
            max(1, int(sprite.get_height() * scale)),
        )
        image = pygame.transform.scale(sprite, size)
        position = (
            scene_rect.x + int(thing.x * scale),
            scene_rect.y + int(thing.y * scale),
        )
        screen.blit(image, position)
    screen.set_clip(previous_clip)
    pygame.draw.rect(screen, SCENE_BORDER, scene_rect, 1)


def scene_viewport_transform(scene: Scene, viewport: pygame.Rect) -> tuple[float, pygame.Rect]:
    scale = min(viewport.width / scene.width, viewport.height / scene.height)
    scene_rect = pygame.Rect(
        0,
        0,
        max(1, int(scene.width * scale)),
        max(1, int(scene.height * scale)),
    )
    scene_rect.center = viewport.center
    return scale, scene_rect


def draw_game_view(
    screen: pygame.Surface,
    game: GameState,
    viewport: pygame.Rect,
    footer: pygame.Rect,
    font: pygame.font.Font,
    small_font: pygame.font.Font,
    restart_button: pygame.Rect,
) -> None:
    scene = game.scene
    screen.blit(font.render(UI_RUN_INSTRUCTIONS, True, TEXT_PRIMARY), (24, 56))
    scale, scene_rect = scene_viewport_transform(scene, viewport)
    pygame.draw.rect(screen, SCENE_BACKGROUND, scene_rect)
    previous_clip = screen.get_clip()
    screen.set_clip(scene_rect)
    for name, thing in scene.things.items():
        if not thing.show or thing.sprite is None:
            continue
        sprite = scene.sprites[thing.sprite]
        size = (
            max(1, int(sprite.get_width() * scale)),
            max(1, int(sprite.get_height() * scale)),
        )
        image = pygame.transform.scale(sprite, size)
        position = (
            scene_rect.x + int(thing.x * scale),
            scene_rect.y + int(thing.y * scale),
        )
        screen.blit(image, position)
        label = small_font.render(name, True, TEXT_BRIGHT)
        screen.blit(label, (position[0], position[1] + size[1] + 2))
    screen.set_clip(previous_clip)
    pygame.draw.rect(screen, SCENE_BORDER, scene_rect, 1)

    pygame.draw.rect(screen, PANEL_BACKGROUND, footer, border_radius=6)
    inventory = ", ".join(sorted(scene.lists["inventory"])) or UI_EMPTY_VALUE
    checks = ", ".join(
        f"{name}={str(value).lower()}" for name, value in scene.checks.items()
    ) or UI_NONE_VALUE
    draw_text_lines(
        screen,
        font,
        f"{game.message}\nInventory: {inventory}\nChecks: {checks}",
        footer.x + 12,
        footer.y + 10,
        footer.width - restart_button.width - 44,
        4,
        TEXT_PRIMARY,
    )
    pygame.draw.rect(screen, BUTTON_PRIMARY, restart_button, border_radius=5)
    screen.blit(small_font.render(UI_RESTART, True, WHITE), (restart_button.x + 25, restart_button.y + 10))


def main() -> None:
    pygame.init()
    pygame.key.start_text_input()
    screen = pygame.display.set_mode((1000, 680))
    pygame.display.set_caption(APP_TITLE)
    text_font = pygame.font.SysFont(*BODY_FONT)
    label_font = pygame.font.SysFont(*LABEL_FONT)
    script = EXAMPLE_SCRIPT
    cursor = 0
    selection_anchor: int | None = None
    preferred_x: int | None = None
    mouse_selecting = False
    input_scroll = 0
    follow_cursor = True
    output_scroll = 0
    undo_stack: list[tuple[str, int, int | None]] = []
    redo_stack: list[tuple[str, int, int | None]] = []
    clipboard_initialized = False
    current_tab = TAB_SCRIPT
    scene: Scene | None = None
    game_state: GameState | None = None
    preview_errors = ""
    sprite_scroll = 0
    sprite_editor_open = False
    sprite_name = UI_DEFAULT_SPRITE_NAME
    sprite_width_text = UI_DEFAULT_SPRITE_DIMENSION
    sprite_height_text = UI_DEFAULT_SPRITE_DIMENSION
    sprite_pixels = [[0 for _ in range(8)] for _ in range(8)]
    sprite_color = SPRITE_DEFAULT_COLOR_VALUE
    sprite_focus: str | None = None
    sprite_code_scroll = 0
    sprite_painting = False
    sprite_editor_message = ""
    output = UI_INITIAL_OUTPUT + EXAMPLE_SCRIPT
    tabs = {
        TAB_SCRIPT: pygame.Rect(24, 16, 110, 34),
        TAB_SPRITES: pygame.Rect(142, 16, 110, 34),
        TAB_SCENE: pygame.Rect(260, 16, 110, 34),
        TAB_RUN: pygame.Rect(378, 16, 110, 34),
    }
    input_box = pygame.Rect(24, 90, 466, 520)
    output_box = pygame.Rect(510, 90, 466, 520)
    preview_box = pygame.Rect(24, 84, 952, 550)
    sprite_new_button = pygame.Rect(832, 48, 144, 34)
    sprite_back_button = pygame.Rect(808, 48, 168, 34)
    sprite_name_box = pygame.Rect(24, 112, 190, 34)
    sprite_width_box = pygame.Rect(238, 112, 100, 34)
    sprite_height_box = pygame.Rect(362, 112, 100, 34)
    sprite_grid_panel = pygame.Rect(24, 158, 540, 416)
    sprite_grid_origin = (38, 172)
    sprite_grid_area = pygame.Rect(38, 172, 512, 386)
    sprite_code_panel = pygame.Rect(580, 112, 396, 462)
    sprite_copy_button = pygame.Rect(824, 588, 152, 42)
    sprite_palette_values = SPRITE_PALETTE_VALUES
    sprite_palette_buttons = [
        pygame.Rect(30 + index * 56, 592, 46, 32)
        for index in range(len(sprite_palette_values))
    ]
    run_viewport = pygame.Rect(24, 84, 952, 430)
    run_footer = pygame.Rect(24, 526, 952, 108)
    compile_button = pygame.Rect(24, 625, 170, 42)
    restart_button = pygame.Rect(840, 560, 120, 44)
    running = True

    def select_tab(name: str) -> None:
        nonlocal current_tab, scene, game_state, preview_errors, sprite_scroll
        current_tab = name
        if name == TAB_SCRIPT:
            return
        errors = compile_script(script)
        if errors:
            scene = None
            game_state = None
            preview_errors = "\n".join(errors)
            return
        try:
            scene = build_scene(script)
            game_state = GameState(scene) if name == TAB_RUN else None
            preview_errors = ""
            sprite_scroll = 0
        except (MemoryError, pygame.error, ValueError) as error:
            scene = None
            game_state = None
            preview_errors = UI_PREVIEW_ERROR.format(error=error)

    def selected_range() -> tuple[int, int] | None:
        if selection_anchor is None or selection_anchor == cursor:
            return None
        return min(selection_anchor, cursor), max(selection_anchor, cursor)

    def remember_edit() -> None:
        undo_stack.append((script, cursor, selection_anchor))
        if len(undo_stack) > 100:
            undo_stack.pop(0)
        redo_stack.clear()

    def replace_selection(text: str) -> None:
        nonlocal script, cursor, selection_anchor, preferred_x
        selection = selected_range()
        start, end = selection if selection is not None else (cursor, cursor)
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        if script[start:end] != text:
            remember_edit()
        script = script[:start] + text + script[end:]
        cursor = start + len(text)
        selection_anchor = None
        preferred_x = None

    def initialize_clipboard() -> None:
        nonlocal clipboard_initialized
        if not clipboard_initialized:
            pygame.scrap.init()
            clipboard_initialized = True

    def copy_selection() -> bool:
        selection = selected_range()
        if selection is None:
            return False
        try:
            initialize_clipboard()
            start, end = selection
            pygame.scrap.put(pygame.SCRAP_TEXT, script[start:end].encode("utf-8"))
            return True
        except pygame.error as error:
            set_output(UI_CLIPBOARD_ERROR.format(error=error))
            return False

    def paste_clipboard() -> None:
        try:
            initialize_clipboard()
            content = pygame.scrap.get(pygame.SCRAP_TEXT)
            if content:
                replace_selection(content.decode("utf-8", errors="replace").rstrip("\x00"))
        except pygame.error as error:
            set_output(UI_CLIPBOARD_ERROR.format(error=error))

    def set_output(text: str) -> None:
        nonlocal output
        output = text

    def sprite_dimensions() -> tuple[int, int] | None:
        try:
            width = int(sprite_width_text)
            height = int(sprite_height_text)
        except ValueError:
            return None
        if 1 <= width <= 32 and 1 <= height <= 32:
            return width, height
        return None

    def sync_sprite_dimensions() -> None:
        nonlocal sprite_pixels, sprite_editor_message
        dimensions = sprite_dimensions()
        if dimensions is None:
            sprite_editor_message = UI_INVALID_DIMENSIONS
            return
        sprite_pixels = resize_sprite_pixels(sprite_pixels, *dimensions)
        sprite_editor_message = ""

    def sprite_declaration() -> str | None:
        dimensions = sprite_dimensions()
        if dimensions is None:
            return None
        try:
            return format_sprite_declaration(sprite_name, sprite_pixels)
        except ValueError:
            return None

    def paint_sprite_cell(position: tuple[int, int], value: int) -> None:
        dimensions = sprite_dimensions()
        if dimensions is None:
            return
        width, height = dimensions
        cell_size = min(24, sprite_grid_area.width // width, sprite_grid_area.height // height)
        grid_rect = pygame.Rect(
            sprite_grid_origin[0],
            sprite_grid_origin[1],
            width * cell_size,
            height * cell_size,
        )
        if grid_rect.collidepoint(position):
            x = (position[0] - grid_rect.x) // cell_size
            y = (position[1] - grid_rect.y) // cell_size
            sprite_pixels[y][x] = value

    def copy_sprite_declaration() -> None:
        nonlocal sprite_editor_message
        declaration = sprite_declaration()
        if declaration is None:
            sprite_editor_message = UI_INVALID_SPRITE_FORM
            return
        try:
            initialize_clipboard()
            pygame.scrap.put(pygame.SCRAP_TEXT, declaration.encode("utf-8"))
            sprite_editor_message = UI_SPRITE_COPIED
        except pygame.error as error:
            sprite_editor_message = UI_CLIPBOARD_ERROR.format(error=error)

    def undo_edit() -> None:
        nonlocal script, cursor, selection_anchor, preferred_x
        if undo_stack:
            redo_stack.append((script, cursor, selection_anchor))
            script, cursor, selection_anchor = undo_stack.pop()
            preferred_x = None

    def redo_edit() -> None:
        nonlocal script, cursor, selection_anchor, preferred_x
        if redo_stack:
            undo_stack.append((script, cursor, selection_anchor))
            script, cursor, selection_anchor = redo_stack.pop()
            preferred_x = None

    def cursor_at_position(position: tuple[int, int]) -> int:
        width = input_box.width - 20
        spans = wrap_lines_with_spans(script, text_font, width)
        first_row = input_scroll
        row = (position[1] - input_box.y - 10) // line_height + first_row
        row = max(0, min(len(spans) - 1, row))
        line, start, _ = spans[row]
        text_x = position[0] - input_box.x - 10
        return nearest_cursor_index(line, start, text_x, text_font)

    def move_cursor(target: int, extend: bool) -> None:
        nonlocal cursor, selection_anchor, preferred_x
        if extend:
            if selection_anchor is None:
                selection_anchor = cursor
        else:
            selection_anchor = None
        cursor = max(0, min(len(script), target))
        preferred_x = None

    def move_vertical(direction: int, extend: bool) -> None:
        nonlocal cursor, selection_anchor, preferred_x
        width = input_box.width - 20
        spans = wrap_lines_with_spans(script, text_font, width)
        current_spans = wrap_lines_with_spans(script[:cursor], text_font, width)
        current = current_spans[-1]
        current_row = len(current_spans) - 1
        if preferred_x is None:
            preferred_x = text_font.size(current[0][:cursor - current[1]])[0]
        target_row = max(0, min(len(spans) - 1, current_row + direction))
        target_line, target_start, _ = spans[target_row]
        if extend:
            if selection_anchor is None:
                selection_anchor = cursor
        else:
            selection_anchor = None
        cursor = nearest_cursor_index(target_line, target_start, preferred_x, text_font)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEWHEEL:
                if current_tab == TAB_SPRITES:
                    if sprite_editor_open and sprite_code_panel.collidepoint(pygame.mouse.get_pos()):
                        sprite_code_scroll = max(0, sprite_code_scroll - event.y * 3)
                    elif not sprite_editor_open:
                        sprite_scroll = max(0, sprite_scroll - event.y)
                elif current_tab == TAB_SCRIPT and input_box.collidepoint(pygame.mouse.get_pos()):
                    input_scroll = max(0, input_scroll - event.y * 3)
                    follow_cursor = False
                elif current_tab == TAB_SCRIPT and output_box.collidepoint(pygame.mouse.get_pos()):
                    output_scroll = max(0, output_scroll - event.y * 3)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                selected_tab = next((name for name, rect in tabs.items() if rect.collidepoint(event.pos)), None)
                if selected_tab:
                    mouse_selecting = False
                    select_tab(selected_tab)
                elif current_tab == TAB_SCRIPT and event.button == 1 and input_box.collidepoint(event.pos):
                    cursor = cursor_at_position(event.pos)
                    selection_anchor = cursor
                    preferred_x = None
                    mouse_selecting = True
                    follow_cursor = True
                elif current_tab == TAB_SCRIPT and compile_button.collidepoint(event.pos):
                    mouse_selecting = False
                    errors = compile_script(script)
                    output = (
                        UI_COMPILE_ERRORS + "\n".join(errors)
                        if errors
                        else UI_NO_SYNTAX_ERRORS
                    )
                    output += UI_VALID_EXAMPLE_OUTPUT + EXAMPLE_SCRIPT
                elif current_tab == TAB_SPRITES and not sprite_editor_open and sprite_new_button.collidepoint(event.pos):
                    sprite_editor_open = True
                    sprite_focus = None
                    sprite_editor_message = ""
                elif current_tab == TAB_SPRITES and sprite_editor_open and event.button in (1, 3):
                    if event.button == 1 and sprite_back_button.collidepoint(event.pos):
                        sprite_editor_open = False
                        sprite_focus = None
                        sprite_painting = False
                    elif sprite_name_box.collidepoint(event.pos):
                        sprite_focus = "name"
                    elif sprite_width_box.collidepoint(event.pos):
                        sprite_focus = "width"
                    elif sprite_height_box.collidepoint(event.pos):
                        sprite_focus = "height"
                    elif event.button == 1 and sprite_copy_button.collidepoint(event.pos):
                        sprite_focus = None
                        copy_sprite_declaration()
                    else:
                        palette_index = next(
                            (
                                index
                                for index, rect in enumerate(sprite_palette_buttons)
                                if rect.collidepoint(event.pos)
                            ),
                            None,
                        )
                        if event.button == 1 and palette_index is not None:
                            sprite_color = sprite_palette_values[palette_index]
                            sprite_focus = None
                        else:
                            sprite_focus = None
                            paint_sprite_cell(
                                event.pos,
                                sprite_color if event.button == 1 else 0,
                            )
                            sprite_painting = True
                elif current_tab == TAB_RUN and game_state is not None and event.button == 1:
                    if restart_button.collidepoint(event.pos):
                        select_tab(TAB_RUN)
                    elif run_viewport.collidepoint(event.pos):
                        scale, scene_rect = scene_viewport_transform(game_state.scene, run_viewport)
                        if scene_rect.collidepoint(event.pos):
                            world_position = (
                                int((event.pos[0] - scene_rect.x) / scale),
                                int((event.pos[1] - scene_rect.y) / scale),
                            )
                            game_state.click_at(world_position)
                elif current_tab == TAB_SPRITES and not sprite_editor_open and event.button in (4, 5):
                    sprite_scroll = max(0, sprite_scroll + (1 if event.button == 5 else -1))
                elif current_tab == TAB_SCRIPT and event.button in (4, 5) and input_box.collidepoint(event.pos):
                    input_scroll = max(0, input_scroll + (3 if event.button == 5 else -3))
                    follow_cursor = False
                elif current_tab == TAB_SCRIPT and event.button in (4, 5) and output_box.collidepoint(event.pos):
                    output_scroll = max(0, output_scroll + (3 if event.button == 5 else -3))
                else:
                    mouse_selecting = False
            elif event.type == pygame.MOUSEMOTION and mouse_selecting:
                cursor = cursor_at_position(event.pos)
                preferred_x = None
                follow_cursor = True
            elif event.type == pygame.MOUSEMOTION and sprite_painting and sprite_editor_open:
                paint_sprite_cell(event.pos, sprite_color)
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                mouse_selecting = False
                sprite_painting = False
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 3:
                sprite_painting = False
            elif event.type == pygame.TEXTINPUT and current_tab == TAB_SCRIPT:
                replace_selection(event.text)
                follow_cursor = True
            elif event.type == pygame.TEXTINPUT and current_tab == TAB_SPRITES and sprite_editor_open:
                if sprite_focus == "name" and re.fullmatch(r"[A-Za-z0-9_]+", event.text):
                    sprite_name += event.text
                    sprite_editor_message = ""
                elif sprite_focus in ("width", "height") and event.text.isdigit():
                    if sprite_focus == "width":
                        sprite_width_text += event.text
                    else:
                        sprite_height_text += event.text
                    sync_sprite_dimensions()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE and current_tab == TAB_SPRITES and sprite_editor_open:
                    sprite_editor_open = False
                    sprite_focus = None
                elif event.key == pygame.K_ESCAPE and current_tab != TAB_SCRIPT:
                    select_tab(TAB_SCRIPT)
                elif current_tab == TAB_SCRIPT:
                    follow_cursor = True
                    control = bool(event.mod & pygame.KMOD_CTRL)
                    shift = bool(event.mod & pygame.KMOD_SHIFT)
                    if control and event.key == pygame.K_a:
                        selection_anchor = 0
                        cursor = len(script)
                        preferred_x = None
                    elif control and event.key == pygame.K_x:
                        if copy_selection():
                            replace_selection("")
                    elif control and event.key == pygame.K_c:
                        copy_selection()
                    elif control and event.key == pygame.K_v:
                        paste_clipboard()
                    elif control and event.key == pygame.K_z:
                        if shift:
                            redo_edit()
                        else:
                            undo_edit()
                    elif control and event.key == pygame.K_y:
                        redo_edit()
                    elif control and event.key == pygame.K_LEFT:
                        target = cursor
                        while target > 0 and script[target - 1].isspace():
                            target -= 1
                        while target > 0 and not script[target - 1].isspace():
                            target -= 1
                        move_cursor(target, shift)
                    elif control and event.key == pygame.K_RIGHT:
                        target = cursor
                        while target < len(script) and not script[target].isspace():
                            target += 1
                        while target < len(script) and script[target].isspace():
                            target += 1
                        move_cursor(target, shift)
                    elif control and event.key == pygame.K_HOME:
                        move_cursor(0, shift)
                    elif control and event.key == pygame.K_END:
                        move_cursor(len(script), shift)
                    elif event.key == pygame.K_BACKSPACE:
                        selection = selected_range()
                        if selection is not None:
                            replace_selection("")
                        elif cursor:
                            remember_edit()
                            script = script[:cursor - 1] + script[cursor:]
                            cursor -= 1
                            selection_anchor = None
                            preferred_x = None
                    elif event.key == pygame.K_DELETE:
                        selection = selected_range()
                        if selection is not None:
                            replace_selection("")
                        elif cursor < len(script):
                            remember_edit()
                            script = script[:cursor] + script[cursor + 1:]
                            selection_anchor = None
                            preferred_x = None
                    elif event.key == pygame.K_LEFT:
                        selection = selected_range()
                        if selection is not None and not shift:
                            move_cursor(selection[0], False)
                        else:
                            move_cursor(cursor - 1, shift)
                    elif event.key == pygame.K_RIGHT:
                        selection = selected_range()
                        if selection is not None and not shift:
                            move_cursor(selection[1], False)
                        else:
                            move_cursor(cursor + 1, shift)
                    elif event.key == pygame.K_UP:
                        move_vertical(-1, shift)
                    elif event.key == pygame.K_DOWN:
                        move_vertical(1, shift)
                    elif event.key == pygame.K_HOME:
                        width = input_box.width - 20
                        row = len(wrap_lines_with_spans(script[:cursor], text_font, width)) - 1
                        move_cursor(wrap_lines_with_spans(script, text_font, width)[row][1], shift)
                    elif event.key == pygame.K_END:
                        width = input_box.width - 20
                        row = len(wrap_lines_with_spans(script[:cursor], text_font, width)) - 1
                        move_cursor(wrap_lines_with_spans(script, text_font, width)[row][2], shift)
                    elif event.key == pygame.K_RETURN:
                        replace_selection("\n")
                    elif event.key == pygame.K_TAB:
                        replace_selection("    ")
                elif current_tab == TAB_SPRITES and sprite_editor_open:
                    if event.key == pygame.K_BACKSPACE and sprite_focus == "name":
                        sprite_name = sprite_name[:-1]
                        sprite_editor_message = ""
                    elif event.key == pygame.K_BACKSPACE and sprite_focus in ("width", "height"):
                        if sprite_focus == "width":
                            sprite_width_text = sprite_width_text[:-1]
                        else:
                            sprite_height_text = sprite_height_text[:-1]
                        sync_sprite_dimensions()
                    elif event.key == pygame.K_a and event.mod & pygame.KMOD_CTRL:
                        if sprite_focus == "name":
                            sprite_name = ""
                        elif sprite_focus == "width":
                            sprite_width_text = ""
                        elif sprite_focus == "height":
                            sprite_height_text = ""
                        sync_sprite_dimensions()

        screen.fill(APP_BACKGROUND)
        for name, rect in tabs.items():
            color = BUTTON_PRIMARY if name == current_tab else CONTROL_BACKGROUND
            pygame.draw.rect(screen, color, rect, border_radius=5)
            screen.blit(label_font.render(name, True, WHITE), (rect.x + 12, rect.y + 7))

        if current_tab == TAB_SCRIPT:
            screen.blit(label_font.render(TAB_SCRIPT, True, TEXT_PRIMARY), (24, 56))
            screen.blit(label_font.render(UI_LANGUAGE_REFERENCE, True, TEXT_PRIMARY), (510, 56))
            pygame.draw.rect(screen, CONTROL_BACKGROUND, input_box, border_radius=6)
            pygame.draw.rect(screen, CONTROL_BACKGROUND, output_box, border_radius=6)
            line_height = text_font.get_linesize()
            visible_rows = (input_box.height - 20) // line_height

            script_lines = wrap_lines_with_spans(script, text_font, input_box.width - 20)
            cursor_lines = wrap_lines_with_spans(script[:cursor], text_font, input_box.width - 20)
            cursor_row = len(cursor_lines) - 1
            max_scroll = max(0, len(script_lines) - visible_rows)
            input_scroll = max(0, min(input_scroll, max_scroll))
            if follow_cursor:
                if cursor_row < input_scroll:
                    input_scroll = cursor_row
                elif cursor_row >= input_scroll + visible_rows:
                    input_scroll = cursor_row - visible_rows + 1
            first_row = input_scroll
            selection = selected_range()
            for row, (line, start, end) in enumerate(script_lines[first_row:first_row + visible_rows]):
                row_y = input_box.y + 10 + row * line_height
                if selection is not None:
                    selected_start = max(start, selection[0])
                    selected_end = min(end, selection[1])
                    if selected_start < selected_end:
                        left = text_font.size(line[:selected_start - start])[0]
                        right = text_font.size(line[:selected_end - start])[0]
                        pygame.draw.rect(
                            screen,
                            BUTTON_PRIMARY,
                            (input_box.x + 10 + left, row_y, right - left, line_height),
                        )
                draw_script_line(
                    screen,
                    text_font,
                    line,
                    input_box.x + 10,
                    row_y,
                )

            if first_row <= cursor_row < first_row + visible_rows:
                cursor_x = input_box.x + 10 + text_font.size(cursor_lines[-1][0])[0]
                cursor_y = input_box.y + 10 + (cursor_row - first_row) * line_height
                pygame.draw.line(screen, CURSOR, (cursor_x, cursor_y), (cursor_x, cursor_y + line_height), 2)
            output_rows = (output_box.height - 20) // line_height
            output_max_scroll = draw_text_lines_with_scroll(
                screen,
                text_font,
                UI_LANGUAGE_OUTPUT_HEADER
                + LANGUAGE_REFERENCE
                + UI_PARSER_OUTPUT_HEADER
                + output,
                output_box.x + 10,
                output_box.y + 10,
                output_box.width - 20,
                output_rows,
                output_scroll,
                TEXT_PRIMARY,
            )
            output_scroll = min(output_scroll, output_max_scroll)
            pygame.draw.rect(screen, BUTTON_PRIMARY, compile_button, border_radius=6)
            screen.blit(label_font.render(UI_COMPILE, True, WHITE), (compile_button.x + 16, compile_button.y + 10))
        elif current_tab == TAB_SPRITES and sprite_editor_open:
            screen.blit(label_font.render(UI_DRAW_SPRITE, True, TEXT_PRIMARY), (24, 56))
            pygame.draw.rect(screen, BUTTON_PRIMARY, sprite_back_button, border_radius=5)
            screen.blit(
                label_font.render(UI_BACK_TO_SPRITES, True, WHITE),
                (sprite_back_button.x + 12, sprite_back_button.y + 7),
            )
            for label, rect, value, focus in (
                (UI_SPRITE_NAME_LABEL, sprite_name_box, sprite_name, "name"),
                (UI_SPRITE_WIDTH_LABEL, sprite_width_box, sprite_width_text, "width"),
                (UI_SPRITE_HEIGHT_LABEL, sprite_height_box, sprite_height_text, "height"),
            ):
                screen.blit(text_font.render(label, True, TEXT_SECONDARY), (rect.x, rect.y - 22))
                pygame.draw.rect(screen, CONTROL_BACKGROUND, rect, border_radius=4)
                pygame.draw.rect(
                    screen,
                    CURSOR if sprite_focus == focus else INPUT_BORDER,
                    rect,
                    2,
                    border_radius=4,
                )
                screen.blit(text_font.render(value, True, TEXT_BRIGHT), (rect.x + 8, rect.y + 7))

            pygame.draw.rect(screen, PANEL_BACKGROUND, sprite_grid_panel, border_radius=6)
            dimensions = sprite_dimensions()
            if dimensions is not None:
                sprite_width, sprite_height = dimensions
                cell_size = min(
                    24,
                    sprite_grid_area.width // sprite_width,
                    sprite_grid_area.height // sprite_height,
                )
                grid_rect = pygame.Rect(
                    sprite_grid_origin[0],
                    sprite_grid_origin[1],
                    sprite_width * cell_size,
                    sprite_height * cell_size,
                )
                pygame.draw.rect(screen, SPRITE_GRID_BACKGROUND, grid_rect)
                for y, row in enumerate(sprite_pixels):
                    for x, value in enumerate(row):
                        cell = pygame.Rect(
                            grid_rect.x + x * cell_size,
                            grid_rect.y + y * cell_size,
                            cell_size,
                            cell_size,
                        )
                        pygame.draw.rect(screen, _sprite_pixel_color(value), cell)
                        pygame.draw.rect(screen, SPRITE_GRID_BORDER, cell, 1)
            else:
                screen.blit(
                    text_font.render(UI_INVALID_SPRITE_DIMENSIONS, True, ERROR_TEXT),
                    (sprite_grid_panel.x + 14, sprite_grid_panel.y + 14),
                )

            pygame.draw.rect(screen, PANEL_BACKGROUND, sprite_code_panel, border_radius=6)
            screen.blit(text_font.render(UI_GENERATED_CODE, True, TEXT_PRIMARY),
                        (sprite_code_panel.x + 12, sprite_code_panel.y + 10))
            declaration = sprite_declaration()
            if declaration is None:
                code_text = UI_INVALID_SPRITE_CODE
            else:
                code_text = declaration
            code_rows = (sprite_code_panel.height - 58) // text_font.get_linesize()
            sprite_code_max_scroll = draw_text_lines_with_scroll(
                screen,
                text_font,
                code_text,
                sprite_code_panel.x + 12,
                sprite_code_panel.y + 38,
                sprite_code_panel.width - 24,
                code_rows,
                sprite_code_scroll,
                TEXT_PRIMARY,
            )
            sprite_code_scroll = min(sprite_code_scroll, sprite_code_max_scroll)
            for value, rect in zip(sprite_palette_values, sprite_palette_buttons):
                pygame.draw.rect(screen, _sprite_pixel_color(value), rect, border_radius=4)
                pygame.draw.rect(
                    screen,
                    WHITE if value == sprite_color else SPRITE_SWATCH_BORDER,
                    rect,
                    3 if value == sprite_color else 1,
                    border_radius=4,
                )
            screen.blit(
                text_font.render(UI_PALETTE_INSTRUCTIONS,
                                 True, TEXT_SECONDARY),
                (24, 634),
            )
            draw_text_lines(
                screen,
                text_font,
                sprite_editor_message,
                sprite_code_panel.x + 10,
                sprite_copy_button.y + 10,
                sprite_copy_button.x - sprite_code_panel.x - 20,
                2,
                SUCCESS_TEXT if sprite_editor_message.startswith(UI_SPRITE_COPIED_PREFIX) else ERROR_TEXT,
            )
            pygame.draw.rect(screen, BUTTON_PRIMARY, sprite_copy_button, border_radius=5)
            screen.blit(label_font.render(UI_COPY_CODE, True, WHITE),
                        (sprite_copy_button.x + 24, sprite_copy_button.y + 10))
        elif current_tab == TAB_SPRITES and not sprite_editor_open:
            if preview_errors:
                draw_text_lines(
                    screen,
                    text_font,
                    UI_FIX_SCRIPT + preview_errors,
                    preview_box.x + 12,
                    preview_box.y + 12,
                    preview_box.width - 24,
                    24,
                    ERROR_ACCENT,
                )
            elif scene is not None:
                max_scroll = draw_sprite_gallery(screen, scene, preview_box, text_font, sprite_scroll)
                sprite_scroll = min(sprite_scroll, max_scroll)
            pygame.draw.rect(screen, BUTTON_PRIMARY, sprite_new_button, border_radius=5)
            screen.blit(label_font.render(UI_DRAW_SPRITE, True, WHITE),
                        (sprite_new_button.x + 12, sprite_new_button.y + 7))
        elif preview_errors:
            draw_text_lines(
                screen,
                text_font,
                UI_FIX_SCRIPT + preview_errors,
                preview_box.x + 12,
                preview_box.y + 12,
                preview_box.width - 24,
                24,
                ERROR_ACCENT,
            )
        elif scene is not None and current_tab == TAB_SCENE:
            draw_scene_preview(screen, scene, preview_box, text_font)
        elif game_state is not None and current_tab == TAB_RUN:
            draw_game_view(
                screen,
                game_state,
                run_viewport,
                run_footer,
                text_font,
                label_font,
                restart_button,
            )

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
