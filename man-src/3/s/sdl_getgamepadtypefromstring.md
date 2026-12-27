---
title: "SDL_GetGamepadTypeFromString(3)"
name: "sdl_getgamepadtypefromstring"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadtypefromstring/"
description: "SDL_GetGamepadTypeFromString – Convert a string into SDL_GamepadType enum."
---

<p>SDL_GetGamepadTypeFromString – Convert a string into <b>SDL_GamepadType</b> enum.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_GamepadType SDL_GetGamepadTypeFromString(const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>This function is called internally to translate <b>SDL_Gamepad</b> mapping strings for the underlying joystick device into the consistent <b>SDL_Gamepad</b> mapping. You do not normally need to call this function unless you are parsing <b>SDL_Gamepad</b> mappings in your own code.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>string representing a <b>SDL_GamepadType</b> type.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_GamepadType</b> enum corresponding to the input string, or <b>SDL_GAMEPAD_TYPE_UNKNOWN</b> if no match was found.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadStringForType</b>(3)</p>
