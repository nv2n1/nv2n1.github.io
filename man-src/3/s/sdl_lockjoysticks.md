---
title: "SDL_LockJoysticks(3)"
name: "sdl_lockjoysticks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_lockjoysticks/"
description: "SDL_LockJoysticks – Locking for atomic access to the joystick API."
---

<p>SDL_LockJoysticks – Locking for atomic access to the joystick API.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
void SDL_LockJoysticks(void);</code></pre><h2>DESCRIPTION</h2>
<p>The SDL joystick functions are thread-safe, however you can lock the joysticks while processing to guarantee that the joystick list won't change and joystick and gamepad events will not be delivered.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
