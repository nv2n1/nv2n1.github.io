---
title: "SDL_CreateProperties(3)"
name: "sdl_createproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createproperties/"
description: "SDL_CreateProperties – Create a group of properties."
---

<p>SDL_CreateProperties – Create a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
SDL_PropertiesID SDL_CreateProperties(void);</code></pre><h2>DESCRIPTION</h2>
<p>All properties are automatically destroyed when <b>SDL_Quit</b>() is called.</p>
 <h2>RETURN VALUE</h2>
<p>Returns an ID for a new group of properties, or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DestroyProperties</b>(3)</p>
