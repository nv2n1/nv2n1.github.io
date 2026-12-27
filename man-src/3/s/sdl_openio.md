---
title: "SDL_OpenIO(3)"
name: "sdl_openio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_openio/"
description: "SDL_OpenIO – Create a custom SDL_IOStream."
---

<p>SDL_OpenIO – Create a custom <b>SDL_IOStream</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
SDL_IOStream * SDL_OpenIO(const SDL_IOStreamInterface *iface, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>Applications do not need to use this function unless they are providing their own <b>SDL_IOStream</b> implementation. If you just need an <b>SDL_IOStream</b> to read/write a common data source, you should use the built-in implementations in SDL, like <b>SDL_IOFromFile</b>() or <b>SDL_IOFromMem</b>(), etc.</p>
<p>This function makes a copy of <b>iface</b> and the caller does not need to keep it around after this call.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>iface</i></dt> 
<dd>the interface that implements this <b>SDL_IOStream</b>, initialized using <b>SDL_INIT_INTERFACE</b>().  </dd> 
<dt><i>userdata</i></dt> 
<dd>the pointer that will be passed to the interface functions.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the allocated memory on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseIO</b>(3), <b>SDL_INIT_INTERFACE</b>(3), <b>SDL_IOFromConstMem</b>(3), <b>SDL_IOFromFile</b>(3), <b>SDL_IOFromMem</b>(3)</p>
