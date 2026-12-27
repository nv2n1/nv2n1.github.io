---
title: "SDL_RenderPresent(3)"
name: "sdl_renderpresent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderpresent/"
description: "SDL_RenderPresent – Update the screen with any rendering performed since the previous call."
---

<p>SDL_RenderPresent – Update the screen with any rendering performed since the previous call.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderPresent(SDL_Renderer *renderer);</code></pre><h2>DESCRIPTION</h2>
<p>SDL's rendering functions operate on a backbuffer; that is, calling a rendering function such as <b>SDL_RenderLine</b>() does not directly put a line on the screen, but rather updates the backbuffer. As such, you compose your entire scene and <i>present</i> the composed backbuffer to the screen as a complete picture.</p>
<p>Therefore, when using SDL's rendering API, one does all drawing intended for the frame, and then calls this function once per frame to present the final drawing to the user.</p>
<p>The backbuffer should be considered invalidated after each present; do not assume that previous contents will exist between frames. You are strongly encouraged to call <b>SDL_RenderClear</b>() to initialize the backbuffer before starting each new frame's drawing, even if you plan to overwrite every pixel.</p>
<p>Please note, that in case of rendering to a texture - there is <b>no need</b> to call <b>SDL_RenderPresent</b> after drawing needed objects to a texture, and should not be done; you are only required to change back the rendering target to default via <b>SDL_SetRenderTarget(renderer, NULL)</b> afterwards, as textures by themselves do not have a concept of backbuffers. Calling <b>SDL_RenderPresent</b> while rendering to a texture will fail.</p>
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
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateRenderer</b>(3), <b>SDL_RenderClear</b>(3), <b>SDL_RenderFillRect</b>(3), <b>SDL_RenderFillRects</b>(3), <b>SDL_RenderLine</b>(3), <b>SDL_RenderLines</b>(3), <b>SDL_RenderPoint</b>(3), <b>SDL_RenderPoints</b>(3), <b>SDL_RenderRect</b>(3), <b>SDL_RenderRects</b>(3), <b>SDL_SetRenderDrawBlendMode</b>(3), <b>SDL_SetRenderDrawColor</b>(3)</p>
