---
title: "SDL_GetJoystickButton(3)"
name: "sdl_getjoystickbutton"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickbutton/"
description: "SDL_GetJoystickButton – Get the current state of a button on a joystick."
---

<p>SDL_GetJoystickButton – Get the current state of a button on a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_GetJoystickButton(SDL_Joystick *joystick, int button);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>an <b>SDL_Joystick</b> structure containing joystick information.</dd> 
<dt><i>button</i></dt> 
<dd>the button index to get the state from; indices start at index 0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the button is pressed, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetNumJoystickButtons</b>(3)</p>
