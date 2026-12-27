---
title: "SDL_GetJoystickFromID(3)"
name: "sdl_getjoystickfromid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickfromid/"
description: "SDL_GetJoystickFromID – Get the SDL_Joystick associated with an instance ID, if it has been opened."
---

<p>SDL_GetJoystickFromID – Get the <b>SDL_Joystick</b> associated with an instance ID, if it has been opened.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
SDL_Joystick * SDL_GetJoystickFromID(SDL_JoystickID instance_id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the instance ID to get the <b>SDL_Joystick</b> for.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_Joystick</b> on success or NULL on failure or if it hasn't been opened yet; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
