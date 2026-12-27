---
title: "SDL_GetJoystickPlayerIndex(3)"
name: "sdl_getjoystickplayerindex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickplayerindex/"
description: "SDL_GetJoystickPlayerIndex – Get the player index of an opened joystick."
---

<p>SDL_GetJoystickPlayerIndex – Get the player index of an opened joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
int SDL_GetJoystickPlayerIndex(SDL_Joystick *joystick);</code></pre><h2>DESCRIPTION</h2>
<p>For XInput controllers this returns the XInput user index. Many joysticks will not be able to supply this information.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the <b>SDL_Joystick</b> obtained from <b>SDL_OpenJoystick</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the player index, or -1 if it's not available.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetJoystickPlayerIndex</b>(3)</p>
