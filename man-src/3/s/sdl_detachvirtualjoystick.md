---
title: "SDL_DetachVirtualJoystick(3)"
name: "sdl_detachvirtualjoystick"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_detachvirtualjoystick/"
description: "SDL_DetachVirtualJoystick – Detach a virtual joystick."
---

<p>SDL_DetachVirtualJoystick – Detach a virtual joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_DetachVirtualJoystick(SDL_JoystickID instance_id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID, previously returned from <b>SDL_AttachVirtualJoystick</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AttachVirtualJoystick</b>(3)</p>
