---
title: "SDL_GetJoystickProductVersion(3)"
name: "sdl_getjoystickproductversion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickproductversion/"
description: "SDL_GetJoystickProductVersion – Get the product version of an opened joystick, if available."
---

<p>SDL_GetJoystickProductVersion – Get the product version of an opened joystick, if available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
Uint16 SDL_GetJoystickProductVersion(SDL_Joystick *joystick);</code></pre><h2>DESCRIPTION</h2>
<p>If the product version isn't available this function returns 0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the <b>SDL_Joystick</b> obtained from <b>SDL_OpenJoystick</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the product version of the selected joystick, or 0 if unavailable.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickProductVersionForID</b>(3)</p>
