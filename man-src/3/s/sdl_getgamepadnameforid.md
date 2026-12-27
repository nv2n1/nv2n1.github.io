---
title: "SDL_GetGamepadNameForID(3)"
name: "sdl_getgamepadnameforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadnameforid/"
description: "SDL_GetGamepadNameForID – Get the implementation dependent name of a gamepad."
---

<p>SDL_GetGamepadNameForID – Get the implementation dependent name of a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
const char * SDL_GetGamepadNameForID(SDL_JoystickID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any gamepads are opened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the selected gamepad. If no name can be found, this function returns NULL; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadName</b>(3), <b>SDL_GetGamepads</b>(3)</p>
