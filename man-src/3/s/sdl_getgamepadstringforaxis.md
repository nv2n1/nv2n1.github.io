---
title: "SDL_GetGamepadStringForAxis(3)"
name: "sdl_getgamepadstringforaxis"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadstringforaxis/"
description: "SDL_GetGamepadStringForAxis – Convert from an SDL_GamepadAxis enum to a string."
---

<p>SDL_GetGamepadStringForAxis – Convert from an <b>SDL_GamepadAxis</b> enum to a string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
const char * SDL_GetGamepadStringForAxis(SDL_GamepadAxis axis);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>axis</i></dt> 
<dd>an enum value for a given <b>SDL_GamepadAxis</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a string for the given axis, or NULL if an invalid axis is specified. The string returned is of the format used by <b>SDL_Gamepad</b> mapping strings.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadAxisFromString</b>(3)</p>
