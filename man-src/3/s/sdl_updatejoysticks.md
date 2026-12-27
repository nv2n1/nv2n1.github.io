---
title: "SDL_UpdateJoysticks(3)"
name: "sdl_updatejoysticks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_updatejoysticks/"
description: "SDL_UpdateJoysticks – Update the current state of the open joysticks."
---

<p>SDL_UpdateJoysticks – Update the current state of the open joysticks.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
void SDL_UpdateJoysticks(void);</code></pre><h2>DESCRIPTION</h2>
<p>This is called automatically by the event loop if any joystick events are enabled.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
