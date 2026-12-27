---
title: "SDL_GetGamepadPathForID(3)"
name: "sdl_getgamepadpathforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadpathforid/"
description: "SDL_GetGamepadPathForID – Get the implementation dependent path of a gamepad."
---

<p>SDL_GetGamepadPathForID – Get the implementation dependent path of a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
const char * SDL_GetGamepadPathForID(SDL_JoystickID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any gamepads are opened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the path of the selected gamepad. If no path can be found, this function returns NULL; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadPath</b>(3), <b>SDL_GetGamepads</b>(3)</p>
