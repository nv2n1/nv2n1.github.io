---
title: "SDL_GetJoystickProduct(3)"
name: "sdl_getjoystickproduct"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickproduct/"
description: "SDL_GetJoystickProduct – Get the USB product ID of an opened joystick, if available."
---

<p>SDL_GetJoystickProduct – Get the USB product ID of an opened joystick, if available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
Uint16 SDL_GetJoystickProduct(SDL_Joystick *joystick);</code></pre><h2>DESCRIPTION</h2>
<p>If the product ID isn't available this function returns 0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the <b>SDL_Joystick</b> obtained from <b>SDL_OpenJoystick</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the USB product ID of the selected joystick, or 0 if unavailable.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickProductForID</b>(3)</p>
