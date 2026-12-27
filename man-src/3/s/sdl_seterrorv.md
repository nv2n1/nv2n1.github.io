---
title: "SDL_SetErrorV(3)"
name: "sdl_seterrorv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_seterrorv/"
description: "SDL_SetErrorV – Set the SDL error message for the current thread."
---

<p>SDL_SetErrorV – Set the SDL error message for the current thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_error.h&gt;
bool SDL_SetErrorV(const char *fmt, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p>Calling this function will replace any previous error message that was set.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>fmt</i></dt> 
<dd>a printf()-style message format string.</dd> 
<dt><i>ap</i></dt> 
<dd>a variable argument list.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns false.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ClearError</b>(3), <b><a href="/docs/linux/man/3-sdl_geterror/">SDL_GetError</a></b>(3), <b>SDL_SetError</b>(3)</p>
