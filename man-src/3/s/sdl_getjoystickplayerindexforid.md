---
title: "SDL_GetJoystickPlayerIndexForID(3)"
name: "sdl_getjoystickplayerindexforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickplayerindexforid/"
description: "SDL_GetJoystickPlayerIndexForID – Get the player index of a joystick."
---

<p>SDL_GetJoystickPlayerIndexForID – Get the player index of a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
int SDL_GetJoystickPlayerIndexForID(SDL_JoystickID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any joysticks are opened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the player index of a joystick, or -1 if it's not available.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickPlayerIndex</b>(3), <b>SDL_GetJoysticks</b>(3)</p>
