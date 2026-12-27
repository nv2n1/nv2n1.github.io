---
title: "SDL_GetGamepadProductVersionForID(3)"
name: "sdl_getgamepadproductversionforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadproductversionforid/"
description: "SDL_GetGamepadProductVersionForID – Get the product version of a gamepad, if available."
---

<p>SDL_GetGamepadProductVersionForID – Get the product version of a gamepad, if available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
Uint16 SDL_GetGamepadProductVersionForID(SDL_JoystickID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any gamepads are opened. If the product version isn't available this function returns 0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the product version of the selected gamepad. If called on an invalid index, this function returns zero.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadProductVersion</b>(3), <b>SDL_GetGamepads</b>(3)</p>
