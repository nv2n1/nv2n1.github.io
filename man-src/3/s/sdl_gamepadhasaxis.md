---
title: "SDL_GamepadHasAxis(3)"
name: "sdl_gamepadhasaxis"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepadhasaxis/"
description: "SDL_GamepadHasAxis – Query whether a gamepad has a given axis."
---

<p>SDL_GamepadHasAxis – Query whether a gamepad has a given axis.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_GamepadHasAxis(SDL_Gamepad *gamepad, SDL_GamepadAxis axis);</code></pre><h2>DESCRIPTION</h2>
<p>This merely reports whether the gamepad's mapping defined this axis, as that is all the information SDL has about the physical device.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad.</dd> 
<dt><i>axis</i></dt> 
<dd>an axis enum value (an <b>SDL_GamepadAxis</b> value).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the gamepad has this axis, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GamepadHasButton</b>(3), <b>SDL_GetGamepadAxis</b>(3)</p>
