---
title: "SDL_LockTextureToSurface(3)"
name: "sdl_locktexturetosurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_locktexturetosurface/"
description: "SDL_LockTextureToSurface – Lock a portion of the texture for write-only pixel access, and expose it as a SDL surface."
---

<p>SDL_LockTextureToSurface – Lock a portion of the texture for <b>write-only</b> pixel access, and expose it as a SDL surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_LockTextureToSurface(SDL_Texture *texture, const SDL_Rect *rect, SDL_Surface **surface);</code></pre><h2>DESCRIPTION</h2>
<p>Besides providing an <b>SDL_Surface</b> instead of raw pixel data, this function operates like <b>SDL_LockTexture</b>.</p>
<p>As an optimization, the pixels made available for editing don't necessarily contain the old texture data. This is a write-only operation, and if you need to keep a copy of the texture data you should do that at the application level.</p>
<p>You must use <b>SDL_UnlockTexture</b>() to unlock the pixels and apply any changes.</p>
<p>The returned surface is freed internally after calling <b>SDL_UnlockTexture</b>() or <b>SDL_DestroyTexture</b>(). The caller should not free it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to lock for access, which must be created with <b>SDL_TEXTUREACCESS_STREAMING</b>.  </dd> 
<dt><i>rect</i></dt> 
<dd>a pointer to the rectangle to lock for access. If the rect is NULL, the entire texture will be locked.</dd> 
<dt><i>surface</i></dt> 
<dd>a pointer to an SDL surface of size <b>rect</b>. Don't assume any specific pixel content.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LockTexture</b>(3), <b>SDL_UnlockTexture</b>(3)</p>
