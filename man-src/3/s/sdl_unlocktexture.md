---
title: "SDL_UnlockTexture(3)"
name: "sdl_unlocktexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unlocktexture/"
description: "SDL_UnlockTexture – Unlock a texture, uploading the changes to video memory, if needed."
---

<p>SDL_UnlockTexture – Unlock a texture, uploading the changes to video memory, if needed.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
void SDL_UnlockTexture(SDL_Texture *texture);</code></pre><h2>DESCRIPTION</h2>
<p><b>Warning</b>: Please note that <b>SDL_LockTexture</b>() is intended to be write-only; it will not guarantee the previous contents of the texture will be provided. You must fully initialize any area of a texture that you lock before unlocking it, as the pixels might otherwise be uninitialized memory.</p>
<p>Which is to say: locking and immediately unlocking a texture can result in corrupted textures, depending on the renderer in use.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>a texture locked by <b>SDL_LockTexture</b>().  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LockTexture</b>(3)</p>
