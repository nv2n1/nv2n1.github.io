---
title: "SDL_GamepadEventsEnabled(3)"
name: "sdl_gamepadeventsenabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepadeventsenabled/"
description: "SDL_GamepadEventsEnabled – Query the state of gamepad event processing."
---

<p>SDL_GamepadEventsEnabled – Query the state of gamepad event processing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_GamepadEventsEnabled(void);</code></pre><h2>DESCRIPTION</h2>
<p>If gamepad events are disabled, you must call <b>SDL_UpdateGamepads</b>() yourself and check the state of the gamepad when you want gamepad information.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true if gamepad events are being processed, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetGamepadEventsEnabled</b>(3)</p>
