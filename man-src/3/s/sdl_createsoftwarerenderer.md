---
title: "SDL_CreateSoftwareRenderer(3)"
name: "sdl_createsoftwarerenderer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createsoftwarerenderer/"
description: "SDL_CreateSoftwareRenderer – Create a 2D software rendering context for a surface."
---

<p>SDL_CreateSoftwareRenderer – Create a 2D software rendering context for a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Renderer * SDL_CreateSoftwareRenderer(SDL_Surface *surface);</code></pre><h2>DESCRIPTION</h2>
<p>Two other API which can be used to create <b>SDL_Renderer</b>: <b>SDL_CreateRenderer</b>() and <b>SDL_CreateWindowAndRenderer</b>(). These can _also_ create a software renderer, but they are intended to be used with an <b>SDL_Window</b> as the final destination and not an <b>SDL_Surface</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure representing the surface where rendering is done.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid rendering context or NULL if there was an error; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DestroyRenderer</b>(3)</p>
