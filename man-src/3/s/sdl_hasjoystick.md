---
title: "SDL_HasJoystick(3)"
name: "sdl_hasjoystick"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hasjoystick/"
description: "SDL_HasJoystick – Return whether a joystick is currently connected."
---

<p>SDL_HasJoystick – Return whether a joystick is currently connected.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_HasJoystick(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns true if a joystick is connected, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoysticks</b>(3)</p>
