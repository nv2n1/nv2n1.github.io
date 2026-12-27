---
title: "SDL_IsTablet(3)"
name: "sdl_istablet"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_istablet/"
description: "SDL_IsTablet – Query if the current device is a tablet."
---

<p>SDL_IsTablet – Query if the current device is a tablet.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
bool SDL_IsTablet(void);</code></pre><h2>DESCRIPTION</h2>
<p>If SDL can't determine this, it will return false.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true if the device is a tablet, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
