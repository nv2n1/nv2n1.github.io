---
title: "SDL_GetJoystickAxis(3)"
name: "sdl_getjoystickaxis"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickaxis/"
description: "SDL_GetJoystickAxis – Get the current state of an axis control on a joystick."
---

<p>SDL_GetJoystickAxis – Get the current state of an axis control on a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
Sint16 SDL_GetJoystickAxis(SDL_Joystick *joystick, int axis);</code></pre><h2>DESCRIPTION</h2>
<p>SDL makes no promises about what part of the joystick any given axis refers to. Your game should have some sort of configuration UI to let users specify what each axis should be bound to. Alternately, SDL's higher-level Game Controller API makes a great effort to apply order to this lower-level interface, so you know that a specific axis is the &quot;left thumb stick,&quot; etc.</p>
<p>The value returned by <b>SDL_GetJoystickAxis</b>() is a signed integer (-32768 to 32767) representing the current position of the axis. It may be necessary to impose certain tolerances on these values to account for jitter.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>an <b>SDL_Joystick</b> structure containing joystick information.</dd> 
<dt><i>axis</i></dt> 
<dd>the axis to query; the axis indices start at index 0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a 16-bit signed integer representing the current position of the axis or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetNumJoystickAxes</b>(3)</p>
