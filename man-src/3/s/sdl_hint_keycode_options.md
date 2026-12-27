---
title: "SDL_HINT_KEYCODE_OPTIONS(3)"
name: "sdl_hint_keycode_options"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_keycode_options/"
description: "SDL_HINT_KEYCODE_OPTIONS – A variable that controls keycode representation in keyboard events."
---

<p>SDL_HINT_KEYCODE_OPTIONS – A variable that controls keycode representation in keyboard events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_KEYCODE_OPTIONS "SDL_KEYCODE_OPTIONS"</code></pre><h2>DESCRIPTION</h2>
<p>This variable is a comma separated set of options for translating keycodes in events:</p>
<p>• &quot;none&quot;: Keycode options are cleared, this overrides other options.</p>
<p>• &quot;hide_numpad&quot;: The numpad keysyms will be translated into their non-numpad versions based on the current NumLock state. For example, <b>SDLK_KP_4</b> would become <b>SDLK_4</b> if <b>SDL_KMOD_NUM</b> is set in the event modifiers, and <b>SDLK_LEFT</b> if it is unset.</p>
<p>• &quot;french_numbers&quot;: The number row on French keyboards is inverted, so pressing the 1 key would yield the keycode <b>SDLK_1</b>, or '1', instead of <b>SDLK_AMPERSAND</b>, or '&amp;'</p>
<p>• &quot;latin_letters&quot;: For keyboards using non-Latin letters, such as Russian or Thai, the letter keys generate keycodes as though it had an English QWERTY layout. e.g. pressing the key associated with <b>SDL_SCANCODE_A</b> on a Russian keyboard would yield 'a' instead of a Cyrillic letter.</p>
<p>The default value for this hint is &quot;french_numbers,latin_letters&quot;</p>
<p>Some platforms like Emscripten only provide modified keycodes and the options are not used.</p>
<p>These options do not affect the return value of <b>SDL_GetKeyFromScancode</b>() or <b>SDL_GetScancodeFromKey</b>(), they just apply to the keycode included in key events.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
