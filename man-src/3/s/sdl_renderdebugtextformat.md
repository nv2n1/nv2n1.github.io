---
title: "SDL_RenderDebugTextFormat(3)"
name: "sdl_renderdebugtextformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderdebugtextformat/"
description: "SDL_RenderDebugTextFormat – Draw debug text to an SDL_Renderer."
---

<p>SDL_RenderDebugTextFormat – Draw debug text to an <b>SDL_Renderer</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderDebugTextFormat(SDL_Renderer *renderer, float x, float y, const char *fmt, ...);</code></pre><h2>DESCRIPTION</h2>
<p>This function will render a printf()-style format string to a renderer. Note that this is a convenience function for debugging, with severe limitations, and is not intended to be used for production apps and games.</p>
<p>For the full list of limitations and other useful information, see <b>SDL_RenderDebugText</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer which should draw the text.</dd> 
<dt><i>x</i></dt> 
<dd>the x coordinate where the top-left corner of the text will draw.</dd> 
<dt><i>y</i></dt> 
<dd>the y coordinate where the top-left corner of the text will draw.</dd> 
<dt><i>fmt</i></dt> 
<dd>the format string to draw.</dd> 
<dt><i>...</i></dt> 
<dd>additional parameters matching % tokens in the <b>fmt</b> string, if any.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderDebugText</b>(3), <b>SDL_DEBUG_TEXT_FONT_CHARACTER_SIZE</b>(3)</p>
