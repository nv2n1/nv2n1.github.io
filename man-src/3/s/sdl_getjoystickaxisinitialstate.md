---
title: "SDL_GetJoystickAxisInitialState(3)"
name: "sdl_getjoystickaxisinitialstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickaxisinitialstate/"
description: "SDL_GetJoystickAxisInitialState – Get the initial state of an axis control on a joystick."
---

<p>SDL_GetJoystickAxisInitialState – Get the initial state of an axis control on a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_GetJoystickAxisInitialState(SDL_Joystick *joystick, int axis, Sint16 *state);</code></pre><h2>DESCRIPTION</h2>
<p>The state is a value ranging from -32768 to 32767.</p>
<p>The axis indices start at index 0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>an <b>SDL_Joystick</b> structure containing joystick information.</dd> 
<dt><i>axis</i></dt> 
<dd>the axis to query; the axis indices start at index 0.</dd> 
<dt><i>state</i></dt> 
<dd>upon return, the initial value is supplied here.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if this axis has any initial value, or false if not.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
