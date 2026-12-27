---
title: "SDL_GetIOStatus(3)"
name: "sdl_getiostatus"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getiostatus/"
description: "SDL_GetIOStatus – Query the stream status of an SDL_IOStream."
---

<p>SDL_GetIOStatus – Query the stream status of an <b>SDL_IOStream</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
SDL_IOStatus SDL_GetIOStatus(SDL_IOStream *context);</code></pre><h2>DESCRIPTION</h2>
<p>This information can be useful to decide if a short read or write was due to an error, an EOF, or a non-blocking operation that isn't yet ready to complete.</p>
<p>An <b>SDL_IOStream</b>'s status is only expected to change after a <b>SDL_ReadIO</b> or <b>SDL_WriteIO</b> call; don't expect it to change if you just call this query function in a tight loop.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>the <b>SDL_IOStream</b> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_IOStatus</b> enum with the current state.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
