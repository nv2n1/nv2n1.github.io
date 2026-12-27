---
title: "SDL_SetGamepadEventsEnabled(3)"
name: "sdl_setgamepadeventsenabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgamepadeventsenabled/"
description: "SDL_SetGamepadEventsEnabled – Set the state of gamepad event processing."
---

<p>SDL_SetGamepadEventsEnabled – Set the state of gamepad event processing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
void SDL_SetGamepadEventsEnabled(bool enabled);</code></pre><h2>DESCRIPTION</h2>
<p>If gamepad events are disabled, you must call <b>SDL_UpdateGamepads</b>() yourself and check the state of the gamepad when you want gamepad information.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>enabled</i></dt> 
<dd>whether to process gamepad events or not.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GamepadEventsEnabled</b>(3), <b>SDL_UpdateGamepads</b>(3)</p>
