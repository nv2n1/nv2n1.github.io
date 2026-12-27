---
title: "SDL_SetJoystickVirtualBall(3)"
name: "sdl_setjoystickvirtualball"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setjoystickvirtualball/"
description: "SDL_SetJoystickVirtualBall – Generate ball motion on an opened virtual joystick."
---

<p>SDL_SetJoystickVirtualBall – Generate ball motion on an opened virtual joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_SetJoystickVirtualBall(SDL_Joystick *joystick, int ball, Sint16 xrel, Sint16 yrel);</code></pre><h2>DESCRIPTION</h2>
<p>Please note that values set here will not be applied until the next call to <b>SDL_UpdateJoysticks</b>, which can either be called directly, or can be called indirectly through various other SDL APIs, including, but not limited to the following: <b>SDL_PollEvent</b>, <b>SDL_PumpEvents</b>, <b>SDL_WaitEventTimeout</b>, <b>SDL_WaitEvent</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the virtual joystick on which to set state.</dd> 
<dt><i>ball</i></dt> 
<dd>the index of the ball on the virtual joystick to update.</dd> 
<dt><i>xrel</i></dt> 
<dd>the relative motion on the X axis.</dd> 
<dt><i>yrel</i></dt> 
<dd>the relative motion on the Y axis.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetJoystickVirtualAxis</b>(3), <b>SDL_SetJoystickVirtualButton</b>(3), <b>SDL_SetJoystickVirtualHat</b>(3), <b>SDL_SetJoystickVirtualTouchpad</b>(3), <b>SDL_SetJoystickVirtualSensorData</b>(3)</p>
