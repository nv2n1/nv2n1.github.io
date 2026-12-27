---
title: "SDL_CloseJoystick(3)"
name: "sdl_closejoystick"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_closejoystick/"
description: "SDL_CloseJoystick – Close a joystick previously opened with SDL_OpenJoystick()."
---

<p>SDL_CloseJoystick – Close a joystick previously opened with <b>SDL_OpenJoystick</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
void SDL_CloseJoystick(SDL_Joystick *joystick);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the joystick device to close.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenJoystick</b>(3)</p>
