---
title: "SDL_SetError(3)"
name: "sdl_seterror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_seterror/"
description: "SDL_SetError – Set the SDL error message for the current thread."
---

<p>SDL_SetError – Set the SDL error message for the current thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_error.h&gt;
bool SDL_SetError(const char *fmt, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Calling this function will replace any previous error message that was set.</p>
<p>This function always returns false, since SDL frequently uses false to signify a failing result, leading to this idiom:</p>

<dl> 
 
<dd> <pre>if (error_code) {
    return SDL_SetError(&quot;This operation has failed: %d&quot;, error_code);
}
    </pre> </dd>
</dl> <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>fmt</i></dt> 
<dd>a printf()-style message format string.</dd> 
<dt><i>...</i></dt> 
<dd>additional parameters matching % tokens in the <b>fmt</b> string, if any.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns false.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ClearError</b>(3), <b><a href="/docs/linux/man/3-sdl_geterror/">SDL_GetError</a></b>(3), <b>SDL_SetErrorV</b>(3)</p>
