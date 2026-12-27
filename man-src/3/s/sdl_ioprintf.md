---
title: "SDL_IOprintf(3)"
name: "sdl_ioprintf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ioprintf/"
description: "SDL_IOprintf – Print to an SDL_IOStream data stream."
---

<p>SDL_IOprintf – Print to an <b>SDL_IOStream</b> data stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
size_t SDL_IOprintf(SDL_IOStream *context, const char *fmt, ...);</code></pre><h2>DESCRIPTION</h2>
<p>This function does formatted printing to the stream.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>a pointer to an <b>SDL_IOStream</b> structure.</dd> 
<dt><i>fmt</i></dt> 
<dd>a printf() style format string.</dd> 
<dt><i>...</i></dt> 
<dd>additional parameters matching % tokens in the <b>fmt</b> string, if any.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes written or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_IOvprintf</b>(3), <b>SDL_WriteIO</b>(3)</p>
