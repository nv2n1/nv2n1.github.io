---
title: "SDL_iconv_open(3)"
name: "sdl_iconv_open"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iconv_open/"
description: "SDL_iconv_open – This function allocates a context for the specified character set conversion."
---

<p>SDL_iconv_open – This function allocates a context for the specified character set conversion.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
SDL_iconv_t SDL_iconv_open(const char *tocode,
                       const char *fromcode);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>tocode</i></dt> 
<dd>The target character encoding, must not be NULL.</dd> 
<dt><i>fromcode</i></dt> 
<dd>The source character encoding, must not be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a handle that must be freed with <b>SDL_iconv_close</b>, or <b>SDL_ICONV_ERROR</b> on failure.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_iconv</b>(3), <b>SDL_iconv_close</b>(3), <b>SDL_iconv_string</b>(3)</p>
