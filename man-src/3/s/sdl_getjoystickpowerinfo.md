---
title: "SDL_GetJoystickPowerInfo(3)"
name: "sdl_getjoystickpowerinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickpowerinfo/"
description: "SDL_GetJoystickPowerInfo – Get the battery state of a joystick."
---

<p>SDL_GetJoystickPowerInfo – Get the battery state of a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
SDL_PowerState SDL_GetJoystickPowerInfo(SDL_Joystick *joystick, int *percent);</code></pre><h2>DESCRIPTION</h2>
<p>You should never take a battery status as absolute truth. Batteries (especially failing batteries) are delicate hardware, and the values reported here are best estimates based on what that hardware reports. It's not uncommon for older batteries to lose stored power much faster than it reports, or completely drain when reporting it has 20 percent left, etc.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the joystick to query.</dd> 
<dt><i>percent</i></dt> 
<dd>a pointer filled in with the percentage of battery life left, between 0 and 100, or NULL to ignore. This will be filled in with -1 we can't determine a value or there is no battery.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current battery state or <b>SDL_POWERSTATE_ERROR</b> on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
