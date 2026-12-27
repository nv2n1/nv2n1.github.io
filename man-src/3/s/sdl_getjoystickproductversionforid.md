---
title: "SDL_GetJoystickProductVersionForID(3)"
name: "sdl_getjoystickproductversionforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickproductversionforid/"
description: "SDL_GetJoystickProductVersionForID – Get the product version of a joystick, if available."
---

<p>SDL_GetJoystickProductVersionForID – Get the product version of a joystick, if available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
Uint16 SDL_GetJoystickProductVersionForID(SDL_JoystickID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any joysticks are opened. If the product version isn't available this function returns 0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the product version of the selected joystick. If called with an invalid instance_id, this function returns 0.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickProductVersion</b>(3), <b>SDL_GetJoysticks</b>(3)</p>
