---
title: "SDL_GetJoystickFirmwareVersion(3)"
name: "sdl_getjoystickfirmwareversion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickfirmwareversion/"
description: "SDL_GetJoystickFirmwareVersion – Get the firmware version of an opened joystick, if available."
---

<p>SDL_GetJoystickFirmwareVersion – Get the firmware version of an opened joystick, if available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
Uint16 SDL_GetJoystickFirmwareVersion(SDL_Joystick *joystick);</code></pre><h2>DESCRIPTION</h2>
<p>If the firmware version isn't available this function returns 0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the <b>SDL_Joystick</b> obtained from <b>SDL_OpenJoystick</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the firmware version of the selected joystick, or 0 if unavailable.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
