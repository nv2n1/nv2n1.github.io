---
title: "SDL_RenderDebugText(3)"
name: "sdl_renderdebugtext"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderdebugtext/"
description: "SDL_RenderDebugText – Draw debug text to an SDL_Renderer."
---

<p>SDL_RenderDebugText – Draw debug text to an <b>SDL_Renderer</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderDebugText(SDL_Renderer *renderer, float x, float y, const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>This function will render a string of text to an <b>SDL_Renderer</b>. Note that this is a convenience function for debugging, with severe limitations, and not intended to be used for production apps and games.</p>
<p>Among these limitations:</p>
<p>• It accepts UTF-8 strings, but will only renders ASCII characters.</p>
<p>• It has a single, tiny size (8x8 pixels). You can use logical presentation or <b>SDL_SetRenderScale</b>() to adjust it.</p>
<p>• It uses a simple, hardcoded bitmap font. It does not allow different font selections and it does not support truetype, for proper scaling.</p>
<p>• It does no word-wrapping and does not treat newline characters as a line break. If the text goes out of the window, it's gone.</p>
<p>For serious text rendering, there are several good options, such as <b>SDL_ttf</b>, stb_truetype, or other external libraries.</p>
<p>On first use, this will create an internal texture for rendering glyphs. This texture will live until the renderer is destroyed.</p>
<p>The text is drawn in the color specified by <b>SDL_SetRenderDrawColor</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer which should draw a line of text.</dd> 
<dt><i>x</i></dt> 
<dd>the x coordinate where the top-left corner of the text will draw.</dd> 
<dt><i>y</i></dt> 
<dd>the y coordinate where the top-left corner of the text will draw.</dd> 
<dt><i>str</i></dt> 
<dd>the string to render.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderDebugTextFormat</b>(3), <b>SDL_DEBUG_TEXT_FONT_CHARACTER_SIZE</b>(3)</p>
