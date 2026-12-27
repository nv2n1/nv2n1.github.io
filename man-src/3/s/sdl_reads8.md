---
title: "SDL_ReadS8(3)"
name: "sdl_reads8"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_reads8/"
description: "SDL_ReadS8 – Use this function to read a signed byte from an SDL_IOStream."
---

<p>SDL_ReadS8 – Use this function to read a signed byte from an <b>SDL_IOStream</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
bool SDL_ReadS8(SDL_IOStream *src, Sint8 *value);</code></pre><h2>DESCRIPTION</h2>
<p>This function will return false when the data stream is completely read, and <b>SDL_GetIOStatus</b>() will return <b>SDL_IO_STATUS_EOF</b>. If false is returned and the stream is not at EOF, <b>SDL_GetIOStatus</b>() will return a different error value and <b>SDL_GetError</b>() will offer a human-readable message.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the <b>SDL_IOStream</b> to read from.</dd> 
<dt><i>value</i></dt> 
<dd>a pointer filled in with the data read.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>Do not use the same <b>SDL_IOStream</b> from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
