---
title: "SDL_GetJoystickProductForID(3)"
name: "sdl_getjoystickproductforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickproductforid/"
description: "SDL_GetJoystickProductForID – Get the USB product ID of a joystick, if available."
---

<p>SDL_GetJoystickProductForID – Get the USB product ID of a joystick, if available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
Uint16 SDL_GetJoystickProductForID(SDL_JoystickID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any joysticks are opened. If the product ID isn't available this function returns 0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the USB product ID of the selected joystick. If called with an invalid instance_id, this function returns 0.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickProduct</b>(3), <b>SDL_GetJoysticks</b>(3)</p>
