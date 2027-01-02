---
title: "TTF_RenderText_Solid_Wrapped(3)"
name: "ttf_rendertext_solid_wrapped"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_rendertext_solid_wrapped/"
description: "TTF_RenderText_Solid_Wrapped – Render word-wrapped UTF-8 text at fast quality to a new 8-bit surface."
---

<p>TTF_RenderText_Solid_Wrapped – Render word-wrapped UTF-8 text at fast quality to a new 8-bit surface.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
SDL_Surface * TTF_RenderText_Solid_Wrapped(TTF_Font *font, const char *text, size_t length, SDL_Color fg, int wrapLength);</code></pre><h2>DESCRIPTION</h2>
<p>This function will allocate a new 8-bit, palettized surface. The surface's 0 pixel will be the colorkey, giving a transparent background. The 1 pixel will be set to the text color.</p>
<p>Text is wrapped to multiple lines on line endings and on word boundaries if it extends beyond <b>wrapLength</b> in pixels.</p>
<p>If wrapLength is 0, this function will only wrap on newline characters.</p>
<p>You can render at other quality levels with</p>
<p><b>TTF_RenderText_Shaded_Wrapped</b> ,</p>
<p><b>TTF_RenderText_Blended_Wrapped</b> , and</p>
<p><b>TTF_RenderText_LCD_Wrapped</b> .</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to render with.</dd> 
<dt><i>text</i></dt> 
<dd>text to render, in UTF-8 encoding.</dd> 
<dt><i>length</i></dt> 
<dd>the length of the text, in bytes, or 0 for null terminated text.</dd> 
<dt><i>fg</i></dt> 
<dd>the foreground color for the text.</dd> 
<dt><i>wrapLength</i></dt> 
<dd>the maximum width of the text surface or 0 to wrap on newline characters.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new 8-bit, palettized surface, or NULL if there was an error.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_RenderText_Blended_Wrapped</b>(3), <b>•</b>(3), <b>TTF_RenderText_LCD_Wrapped</b>(3), <b>•</b>(3), <b>TTF_RenderText_Shaded_Wrapped</b>(3), <b>•</b>(3), <b>TTF_RenderText_Solid</b>(3)</p>
