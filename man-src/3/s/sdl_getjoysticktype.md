---
title: "SDL_GetJoystickType(3)"
name: "sdl_getjoysticktype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoysticktype/"
description: "SDL_GetJoystickType – Get the type of an opened joystick."
---

<p>SDL_GetJoystickType – Get the type of an opened joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
SDL_JoystickType SDL_GetJoystickType(SDL_Joystick *joystick);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the <b>SDL_Joystick</b> obtained from <b>SDL_OpenJoystick</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_JoystickType</b> of the selected joystick.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickTypeForID</b>(3)</p>
