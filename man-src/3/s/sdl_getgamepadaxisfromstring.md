---
title: "SDL_GetGamepadAxisFromString(3)"
name: "sdl_getgamepadaxisfromstring"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadaxisfromstring/"
description: "SDL_GetGamepadAxisFromString – Convert a string into SDL_GamepadAxis enum."
---

<p>SDL_GetGamepadAxisFromString – Convert a string into <b>SDL_GamepadAxis</b> enum.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_GamepadAxis SDL_GetGamepadAxisFromString(const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>This function is called internally to translate <b>SDL_Gamepad</b> mapping strings for the underlying joystick device into the consistent <b>SDL_Gamepad</b> mapping. You do not normally need to call this function unless you are parsing <b>SDL_Gamepad</b> mappings in your own code.</p>
<p>Note specially that &quot;righttrigger&quot; and &quot;lefttrigger&quot; map to <b>SDL_GAMEPAD_AXIS_RIGHT_TRIGGER</b> and <b>SDL_GAMEPAD_AXIS_LEFT_TRIGGER</b>, respectively.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>string representing a <b>SDL_Gamepad</b> axis.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_GamepadAxis</b> enum corresponding to the input string, or <b>SDL_GAMEPAD_AXIS_INVALID</b> if no match was found.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadStringForAxis</b>(3)</p>
