---
title: "SDL_GetJoystickHat(3)"
name: "sdl_getjoystickhat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickhat/"
description: "SDL_GetJoystickHat – Get the current state of a POV hat on a joystick."
---

<p>SDL_GetJoystickHat – Get the current state of a POV hat on a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
Uint8 SDL_GetJoystickHat(SDL_Joystick *joystick, int hat);
#define SDL_HAT_CENTERED    0x00u
#define SDL_HAT_UP          0x01u
#define SDL_HAT_RIGHT       0x02u
#define SDL_HAT_DOWN        0x04u
#define SDL_HAT_LEFT        0x08u
#define SDL_HAT_RIGHTUP     (SDL_HAT_RIGHT|SDL_HAT_UP)
#define SDL_HAT_RIGHTDOWN   (SDL_HAT_RIGHT|SDL_HAT_DOWN)
#define SDL_HAT_LEFTUP      (SDL_HAT_LEFT|SDL_HAT_UP)
#define SDL_HAT_LEFTDOWN    (SDL_HAT_LEFT|SDL_HAT_DOWN)</code></pre><h2>DESCRIPTION</h2>
<p>The returned value will be one of the <b>SDL_HAT_*</b> values.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>an <b>SDL_Joystick</b> structure containing joystick information.</dd> 
<dt><i>hat</i></dt> 
<dd>the hat index to get the state from; indices start at index 0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current hat position.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetNumJoystickHats</b>(3)</p>
