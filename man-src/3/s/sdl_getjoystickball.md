---
title: "SDL_GetJoystickBall(3)"
name: "sdl_getjoystickball"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickball/"
description: "SDL_GetJoystickBall – Get the ball axis change since the last poll."
---

<p>SDL_GetJoystickBall – Get the ball axis change since the last poll.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_GetJoystickBall(SDL_Joystick *joystick, int ball, int *dx, int *dy);</code></pre><h2>DESCRIPTION</h2>
<p>Trackballs can only return relative motion since the last call to <b>SDL_GetJoystickBall</b>(), these motion deltas are placed into <b>dx</b> and <b>dy</b>.</p>
<p>Most joysticks do not have trackballs.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the <b>SDL_Joystick</b> to query.</dd> 
<dt><i>ball</i></dt> 
<dd>the ball index to query; ball indices start at index 0.</dd> 
<dt><i>dx</i></dt> 
<dd>stores the difference in the x axis position since the last poll.</dd> 
<dt><i>dy</i></dt> 
<dd>stores the difference in the y axis position since the last poll.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetNumJoystickBalls</b>(3)</p>
