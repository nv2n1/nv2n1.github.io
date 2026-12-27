---
title: "SDL_GetGamepadMappingForID(3)"
name: "sdl_getgamepadmappingforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadmappingforid/"
description: "SDL_GetGamepadMappingForID – Get the mapping of a gamepad."
---

<p>SDL_GetGamepadMappingForID – Get the mapping of a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
char * SDL_GetGamepadMappingForID(SDL_JoystickID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any gamepads are opened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the mapping string. Returns NULL if no mapping is available. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepads</b>(3), <b>SDL_GetGamepadMapping</b>(3)</p>
