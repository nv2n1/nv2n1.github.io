---
title: "SDL_SetJoystickEventsEnabled(3)"
name: "sdl_setjoystickeventsenabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setjoystickeventsenabled/"
description: "SDL_SetJoystickEventsEnabled – Set the state of joystick event processing."
---

<p>SDL_SetJoystickEventsEnabled – Set the state of joystick event processing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
void SDL_SetJoystickEventsEnabled(bool enabled);</code></pre><h2>DESCRIPTION</h2>
<p>If joystick events are disabled, you must call <b>SDL_UpdateJoysticks</b>() yourself and check the state of the joystick when you want joystick information.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>enabled</i></dt> 
<dd>whether to process joystick events or not.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_JoystickEventsEnabled</b>(3), <b>SDL_UpdateJoysticks</b>(3)</p>
