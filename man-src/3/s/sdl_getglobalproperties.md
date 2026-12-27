---
title: "SDL_GetGlobalProperties(3)"
name: "sdl_getglobalproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getglobalproperties/"
description: "SDL_GetGlobalProperties – Get the global SDL properties."
---

<p>SDL_GetGlobalProperties – Get the global SDL properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
SDL_PropertiesID SDL_GetGlobalProperties(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
