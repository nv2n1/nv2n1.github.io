---
title: "SDL_IsJoystickVirtual(3)"
name: "sdl_isjoystickvirtual"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isjoystickvirtual/"
description: "SDL_IsJoystickVirtual – Query whether or not a joystick is virtual."
---

<p>SDL_IsJoystickVirtual – Query whether or not a joystick is virtual.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_IsJoystickVirtual(SDL_JoystickID instance_id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the joystick is virtual, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
