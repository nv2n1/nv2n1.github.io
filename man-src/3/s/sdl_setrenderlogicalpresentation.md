---
title: "SDL_SetRenderLogicalPresentation(3)"
name: "sdl_setrenderlogicalpresentation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setrenderlogicalpresentation/"
description: "SDL_SetRenderLogicalPresentation – Set a device-independent resolution and presentation mode for rendering."
---

<p>SDL_SetRenderLogicalPresentation – Set a device-independent resolution and presentation mode for rendering.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetRenderLogicalPresentation(SDL_Renderer *renderer, int w, int h, SDL_RendererLogicalPresentation mode);</code></pre><h2>DESCRIPTION</h2>
<p>This function sets the width and height of the logical rendering output. The renderer will act as if the current render target is always the requested dimensions, scaling to the actual resolution as necessary.</p>
<p>This can be useful for games that expect a fixed size, but would like to scale the output to whatever is available, regardless of how a user resizes a window, or if the display is high DPI.</p>
<p>Logical presentation can be used with both render target textures and the renderer's window; the state is unique to each render target, and this function sets the state for the current render target. It might be useful to draw to a texture that matches the window dimensions with logical presentation enabled, and then draw that texture across the entire window with logical presentation disabled. Be careful not to render both with logical presentation enabled, however, as this could produce double-letterboxing, etc.</p>
<p>You can disable logical coordinates by setting the mode to <b>SDL_LOGICAL_PRESENTATION_DISABLED</b>, and in that case you get the full pixel resolution of the render target; it is safe to toggle logical presentation during the rendering of a frame: perhaps most of the rendering is done to specific dimensions but to make fonts look sharp, the app turns off logical presentation while drawing text, for example.</p>
<p>You can convert coordinates in an event into rendering coordinates using <b>SDL_ConvertEventToRenderCoordinates</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>w</i></dt> 
<dd>the width of the logical resolution.</dd> 
<dt><i>h</i></dt> 
<dd>the height of the logical resolution.</dd> 
<dt><i>mode</i></dt> 
<dd>the presentation mode used.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ConvertEventToRenderCoordinates</b>(3), <b>SDL_GetRenderLogicalPresentation</b>(3), <b>SDL_GetRenderLogicalPresentationRect</b>(3)</p>
