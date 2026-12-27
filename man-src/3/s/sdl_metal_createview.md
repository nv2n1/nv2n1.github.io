---
title: "SDL_Metal_CreateView(3)"
name: "sdl_metal_createview"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_metal_createview/"
description: "SDL_Metal_CreateView – Create a CAMetalLayer-backed NSView/UIView and attach it to the specified window."
---

<p>SDL_Metal_CreateView – Create a CAMetalLayer-backed NSView/UIView and attach it to the specified window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_metal.h&gt;
SDL_MetalView SDL_Metal_CreateView(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>On macOS, this does <i>not</i> associate a MTLDevice with the CAMetalLayer on its own. It is up to user code to do that.</p>
<p>The returned handle can be casted directly to a NSView or UIView. To access the backing CAMetalLayer, call <b>SDL_Metal_GetLayer</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns handle NSView or UIView.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_Metal_DestroyView</b>(3), <b>SDL_Metal_GetLayer</b>(3)</p>
