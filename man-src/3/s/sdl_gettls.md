---
title: "SDL_GetTLS(3)"
name: "sdl_gettls"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettls/"
description: "SDL_GetTLS – Get the current thread's value associated with a thread local storage ID."
---

<p>SDL_GetTLS – Get the current thread's value associated with a thread local storage ID.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
void * SDL_GetTLS(SDL_TLSID *id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>id</i></dt> 
<dd>a pointer to the thread local storage ID, may not be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the value associated with the ID for the current thread or NULL if no value has been set; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetTLS</b>(3)</p>
