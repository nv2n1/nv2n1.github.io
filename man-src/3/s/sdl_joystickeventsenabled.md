---
title: "SDL_JoystickEventsEnabled(3)"
name: "sdl_joystickeventsenabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_joystickeventsenabled/"
description: "SDL_JoystickEventsEnabled – Query the state of joystick event processing."
---

<p>SDL_JoystickEventsEnabled – Query the state of joystick event processing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_JoystickEventsEnabled(void);</code></pre><h2>DESCRIPTION</h2>
<p>If joystick events are disabled, you must call <b>SDL_UpdateJoysticks</b>() yourself and check the state of the joystick when you want joystick information.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true if joystick events are being processed, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetJoystickEventsEnabled</b>(3)</p>
