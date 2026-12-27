---
title: "SDL_SendJoystickEffect(3)"
name: "sdl_sendjoystickeffect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sendjoystickeffect/"
description: "SDL_SendJoystickEffect – Send a joystick specific effect packet."
---

<p>SDL_SendJoystickEffect – Send a joystick specific effect packet.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_SendJoystickEffect(SDL_Joystick *joystick, const void *data, int size);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the joystick to affect.</dd> 
<dt><i>data</i></dt> 
<dd>the data to send to the joystick.</dd> 
<dt><i>size</i></dt> 
<dd>the size of the data to send to the joystick.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
