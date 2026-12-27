---
title: "SDL_UnlockJoysticks(3)"
name: "sdl_unlockjoysticks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unlockjoysticks/"
description: "SDL_UnlockJoysticks – Unlocking for atomic access to the joystick API."
---

<p>SDL_UnlockJoysticks – Unlocking for atomic access to the joystick API.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
void SDL_UnlockJoysticks(void);</code></pre><h2>THREAD SAFETY</h2>
<p>This should be called from the same thread that called <b>SDL_LockJoysticks</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
