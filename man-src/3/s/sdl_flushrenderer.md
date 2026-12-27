---
title: "SDL_FlushRenderer(3)"
name: "sdl_flushrenderer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_flushrenderer/"
description: "SDL_FlushRenderer – Force the rendering context to flush any pending commands and state."
---

<p>SDL_FlushRenderer – Force the rendering context to flush any pending commands and state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_FlushRenderer(SDL_Renderer *renderer);</code></pre><h2>DESCRIPTION</h2>
<p>You do not need to (and in fact, shouldn't) call this function unless you are planning to call into OpenGL/Direct3D/Metal/whatever directly, in addition to using an <b>SDL_Renderer</b>.</p>
<p>This is for a very-specific case: if you are using SDL's render API, and you plan to make OpenGL/D3D/whatever calls in addition to SDL render API calls. If this applies, you should call this function between calls to SDL's render API and the low-level API you're using in cooperation.</p>
<p>In all other cases, you can ignore this function.</p>
<p>This call makes SDL flush any pending rendering work it was queueing up to do later in a single batch, and marks any internal cached state as invalid, so it'll prepare all its state again later, from scratch.</p>
<p>This means you do not need to save state in your rendering code to protect the SDL renderer. However, there lots of arbitrary pieces of Direct3D and OpenGL state that can confuse things; you should use your best judgment and be prepared to make changes if specific state needs to be protected.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
