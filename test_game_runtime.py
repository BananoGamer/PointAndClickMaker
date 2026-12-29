from pathlib import Path
import unittest

import pygame

from colors import (
    BLACK,
    RED,
    SCRIPT_ATTRIBUTE,
    SCRIPT_CHECK,
    SCRIPT_CLICK,
    SCRIPT_COMMA,
    SCRIPT_NAME,
    SCRIPT_SPRITE,
    SCRIPT_THING,
)
from interpreter import (
    EXAMPLE_SCRIPT,
    GameState,
    build_scene,
    compile_script,
    format_sprite_declaration,
    resize_sprite_pixels,
    script_syntax_spans,
)


class GameRuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        pygame.init()

    def test_observatory_puzzle_reveals_items_and_can_be_completed(self) -> None:
        sample_script = Path(__file__).with_name("clockwork_observatory.pac").read_text(
            encoding="utf-8"
        )
        self.assertEqual(sample_script.splitlines(), EXAMPLE_SCRIPT.splitlines())
        self.assertEqual(compile_script(sample_script), [])
        game = GameState(build_scene(sample_script))

        game.click_thing("door")
        self.assertIn("Still needed: key, lens, passcode, lever.", game.message)
        game.click_thing("note")
        self.assertTrue(game.scene.things["key"].show)
        game.click_thing("lever")
        game.click_thing("key")
        self.assertTrue(game.scene.things["lens"].show)
        self.assertTrue(game.scene.checks["c_aligned"])
        game.click_thing("dial")
        self.assertTrue(game.scene.things["passcode"].show)
        game.click_thing("lens")
        game.click_thing("passcode")
        game.click_thing("door")

        self.assertTrue(game.won)
        self.assertEqual(game.message, "Puzzle solved!")

    def test_click_does_not_automatically_set_found(self) -> None:
        script = """screen.x = 100
screen.y = 100
thing statue: show:true, found:false, x:10, y:10"""
        game = GameState(build_scene(script))

        game.click_thing("statue")

        self.assertFalse(game.scene.things["statue"].found)

    def test_sprite_values_map_to_a_rainbow_palette(self) -> None:
        script = """screen.x = 8
screen.y = 8
sprite palette: (5,1) [0 1 64 128 255]"""
        sprite = build_scene(script).sprites["palette"]
        colors = [tuple(sprite.get_at((x, 0))[:3]) for x in range(5)]

        self.assertEqual(colors[0], BLACK)
        self.assertEqual(colors[1], RED)
        self.assertEqual(len(set(colors[1:])), 4)
        self.assertTrue(all(max(color) > min(color) for color in colors[1:]))

    def test_drawn_sprite_declaration_is_valid_script(self) -> None:
        declaration = format_sprite_declaration("drawn", [[0, 220], [32, 255]])
        script = f"screen.x = 8\nscreen.y = 8\n{declaration}"

        self.assertEqual(
            declaration,
            "sprite drawn: (2,2) [0 220, 32 255]",
        )
        self.assertEqual(compile_script(script), [])
        self.assertEqual(build_scene(script).sprites["drawn"].get_size(), (2, 2))

    def test_resizing_sprite_pixels_preserves_existing_art(self) -> None:
        self.assertEqual(
            resize_sprite_pixels([[12, 34], [56, 78]], 3, 1),
            [[12, 34, 0]],
        )

    def test_script_syntax_spans_colorize_language_parts(self) -> None:
        thing_spans = dict(script_syntax_spans("thing key: show:true"))
        sprite_spans = dict(script_syntax_spans("sprite s_door: (4,4) [255]"))
        check_spans = dict(script_syntax_spans("check c_door.false"))
        click_spans = dict(script_syntax_spans("key.click:"))
        comma_spans = dict(script_syntax_spans("thing key: show:true, found:false"))

        self.assertEqual(thing_spans["thing"], SCRIPT_THING)
        self.assertEqual(thing_spans["key"], SCRIPT_NAME)
        self.assertEqual(thing_spans["show"], SCRIPT_ATTRIBUTE)
        self.assertEqual(sprite_spans["sprite"], SCRIPT_SPRITE)
        self.assertEqual(sprite_spans["s_door"], SCRIPT_NAME)
        self.assertEqual(check_spans["check"], SCRIPT_CHECK)
        self.assertEqual(check_spans["c_door"], SCRIPT_NAME)
        self.assertEqual(click_spans[".click"], SCRIPT_CLICK)
        self.assertEqual(comma_spans[","], SCRIPT_COMMA)


if __name__ == "__main__":
    unittest.main()
