---
title: "SDL_GetIOProperties(3)"
name: "sdl_getioproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getioproperties/"
description: "SDL_GetIOProperties – Get the properties associated with an SDL_IOStream."
---

<p>SDL_GetIOProperties – Get the properties associated with an <b>SDL_IOStream</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
SDL_PropertiesID SDL_GetIOProperties(SDL_IOStream *context);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>a pointer to an <b>SDL_IOStream</b> structure.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
