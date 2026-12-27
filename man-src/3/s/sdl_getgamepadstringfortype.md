---
title: "SDL_GetGamepadStringForType(3)"
name: "sdl_getgamepadstringfortype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadstringfortype/"
description: "SDL_GetGamepadStringForType – Convert from an SDL_GamepadType enum to a string."
---

<p>SDL_GetGamepadStringForType – Convert from an <b>SDL_GamepadType</b> enum to a string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
const char * SDL_GetGamepadStringForType(SDL_GamepadType type);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>an enum value for a given <b>SDL_GamepadType</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a string for the given type, or NULL if an invalid type is specified. The string returned is of the format used by <b>SDL_Gamepad</b> mapping strings.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadTypeFromString</b>(3)</p>
