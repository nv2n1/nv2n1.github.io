---
title: "SDL_SetJoystickLED(3)"
name: "sdl_setjoystickled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setjoystickled/"
description: "SDL_SetJoystickLED – Update a joystick's LED color."
---

<p>SDL_SetJoystickLED – Update a joystick's LED color.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_SetJoystickLED(SDL_Joystick *joystick, Uint8 red, Uint8 green, Uint8 blue);</code></pre><h2>DESCRIPTION</h2>
<p>An example of a joystick LED is the light on the back of a PlayStation 4's DualShock 4 controller.</p>
<p>For joysticks with a single color LED, the maximum of the RGB values will be used as the LED brightness.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the joystick to update.</dd> 
<dt><i>red</i></dt> 
<dd>the intensity of the red LED.</dd> 
<dt><i>green</i></dt> 
<dd>the intensity of the green LED.</dd> 
<dt><i>blue</i></dt> 
<dd>the intensity of the blue LED.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
