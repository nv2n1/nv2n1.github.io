---
title: "SDL_IsDeXMode(3)"
name: "sdl_isdexmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isdexmode/"
description: "SDL_IsDeXMode – Query if the application is running on a Samsung DeX docking station."
---

<p>SDL_IsDeXMode – Query if the application is running on a Samsung DeX docking station.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
bool SDL_IsDeXMode(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns true if this is a DeX docking station, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
