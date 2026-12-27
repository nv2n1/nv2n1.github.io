---
title: "SDL_GetIOSize(3)"
name: "sdl_getiosize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getiosize/"
description: "SDL_GetIOSize – Use this function to get the size of the data stream in an SDL_IOStream."
---

<p>SDL_GetIOSize – Use this function to get the size of the data stream in an <b>SDL_IOStream</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
Sint64 SDL_GetIOSize(SDL_IOStream *context);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>the <b>SDL_IOStream</b> to get the size of the data stream from.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the size of the data stream in the <b>SDL_IOStream</b> on success or a negative error code on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
