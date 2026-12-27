---
title: "SDL_AttachVirtualJoystick(3)"
name: "sdl_attachvirtualjoystick"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_attachvirtualjoystick/"
description: "SDL_AttachVirtualJoystick – Attach a new virtual joystick."
---

<p>SDL_AttachVirtualJoystick – Attach a new virtual joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
SDL_JoystickID SDL_AttachVirtualJoystick(const SDL_VirtualJoystickDesc *desc);</code></pre><h2>DESCRIPTION</h2>
<p>Apps can create virtual joysticks, that exist without hardware directly backing them, and have program-supplied inputs. Once attached, a virtual joystick looks like any other joystick that SDL can access. These can be used to make other things look like joysticks, or provide pre-recorded input, etc.</p>
<p>Once attached, the app can send joystick inputs to the new virtual joystick using <b>SDL_SetJoystickVirtualAxis</b>(), etc.</p>
<p>When no longer needed, the virtual joystick can be removed by calling <b>SDL_DetachVirtualJoystick</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>desc</i></dt> 
<dd>joystick description, initialized using <b>SDL_INIT_INTERFACE</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the joystick instance ID, or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DetachVirtualJoystick</b>(3), <b>SDL_SetJoystickVirtualAxis</b>(3), <b>SDL_SetJoystickVirtualButton</b>(3), <b>SDL_SetJoystickVirtualBall</b>(3), <b>SDL_SetJoystickVirtualHat</b>(3), <b>SDL_SetJoystickVirtualTouchpad</b>(3), <b>SDL_SetJoystickVirtualSensorData</b>(3)</p>
