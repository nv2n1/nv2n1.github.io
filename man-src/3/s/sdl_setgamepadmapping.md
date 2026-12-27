---
title: "SDL_SetGamepadMapping(3)"
name: "sdl_setgamepadmapping"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgamepadmapping/"
description: "SDL_SetGamepadMapping – Set the current mapping of a joystick or gamepad."
---

<p>SDL_SetGamepadMapping – Set the current mapping of a joystick or gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_SetGamepadMapping(SDL_JoystickID instance_id, const char *mapping);</code></pre><h2>DESCRIPTION</h2>
<p>Details about mappings are discussed with <b>SDL_AddGamepadMapping</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd> 
<dt><i>mapping</i></dt> 
<dd>the mapping to use for this device, or NULL to clear the mapping.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddGamepadMapping</b>(3), <b>SDL_GetGamepadMapping</b>(3)</p>
