---
title: "SDL_LockTexture(3)"
name: "sdl_locktexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_locktexture/"
description: "SDL_LockTexture – Lock a portion of the texture for write-only pixel access."
---

<p>SDL_LockTexture – Lock a portion of the texture for <b>write-only</b> pixel access.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_LockTexture(SDL_Texture *texture,
                const SDL_Rect *rect,
                void **pixels, int *pitch);</code></pre><h2>DESCRIPTION</h2>
<p>As an optimization, the pixels made available for editing don't necessarily contain the old texture data. This is a write-only operation, and if you need to keep a copy of the texture data you should do that at the application level.</p>
<p>You must use <b>SDL_UnlockTexture</b>() to unlock the pixels and apply any changes.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to lock for access, which was created with <b>SDL_TEXTUREACCESS_STREAMING</b>.  </dd> 
<dt><i>rect</i></dt> 
<dd>an <b>SDL_Rect</b> structure representing the area to lock for access; NULL to lock the entire texture.</dd> 
<dt><i>pixels</i></dt> 
<dd>this is filled in with a pointer to the locked pixels, appropriately offset by the locked area.</dd> 
<dt><i>pitch</i></dt> 
<dd>this is filled in with the pitch of the locked pixels; the pitch is the length of one row in bytes.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false if the texture is not valid or was not created with <b>SDL_TEXTUREACCESS_STREAMING</b>; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LockTextureToSurface</b>(3), <b>SDL_UnlockTexture</b>(3)</p>
