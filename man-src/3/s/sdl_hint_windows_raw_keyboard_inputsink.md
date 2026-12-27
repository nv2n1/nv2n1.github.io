---
title: "SDL_HINT_WINDOWS_RAW_KEYBOARD_INPUTSINK(3)"
name: "sdl_hint_windows_raw_keyboard_inputsink"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_windows_raw_keyboard_inputsink/"
description: "SDL_HINT_WINDOWS_RAW_KEYBOARD_INPUTSINK – A variable controlling whether the RIDEV_INPUTSINK flag is set when enabling Windows raw keyboard events."
---

<p>SDL_HINT_WINDOWS_RAW_KEYBOARD_INPUTSINK – A variable controlling whether the RIDEV_INPUTSINK flag is set when enabling Windows raw keyboard events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOWS_RAW_KEYBOARD_INPUTSINK "SDL_WINDOWS_RAW_KEYBOARD_INPUTSINK"</code></pre><h2>DESCRIPTION</h2>
<p>This enables the window to still receive input even if not in foreground.</p>
<p>Focused windows that receive text input will still prevent input events from triggering.</p>
<p>• &quot;0&quot;: Input is not received when not in focus or foreground. (default)</p>
<p>• &quot;1&quot;: Input will be received even when not in focus or foreground.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.4.</p>
