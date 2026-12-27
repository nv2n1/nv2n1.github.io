---
title: "SDL_iconv_close(3)"
name: "sdl_iconv_close"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iconv_close/"
description: "SDL_iconv_close – This function frees a context used for character set conversion."
---

<p>SDL_iconv_close – This function frees a context used for character set conversion.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_iconv_close(SDL_iconv_t cd);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>cd</i></dt> 
<dd>The character set conversion handle.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on failure.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_iconv</b>(3), <b>SDL_iconv_open</b>(3), <b>SDL_iconv_string</b>(3)</p>
