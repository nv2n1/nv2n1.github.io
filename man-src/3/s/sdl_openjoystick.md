---
title: "SDL_OpenJoystick(3)"
name: "sdl_openjoystick"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_openjoystick/"
description: "SDL_OpenJoystick – Open a joystick for use."
---

<p>SDL_OpenJoystick – Open a joystick for use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
SDL_Joystick * SDL_OpenJoystick(SDL_JoystickID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>The joystick subsystem must be initialized before a joystick can be opened for use.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a joystick identifier or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseJoystick</b>(3)</p>
