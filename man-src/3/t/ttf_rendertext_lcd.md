---
title: "TTF_RenderText_LCD(3)"
name: "ttf_rendertext_lcd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_rendertext_lcd/"
description: "TTF_RenderText_LCD – Render UTF-8 text at LCD subpixel quality to a new ARGB surface."
---

<p>TTF_RenderText_LCD – Render UTF-8 text at LCD subpixel quality to a new ARGB surface.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
SDL_Surface * TTF_RenderText_LCD(TTF_Font *font, const char *text, size_t length, SDL_Color fg, SDL_Color bg);</code></pre><h2>DESCRIPTION</h2>
<p>This function will allocate a new 32-bit, ARGB surface, and render alpha-blended text using FreeType's LCD subpixel rendering. This function returns the new surface, or NULL if there was an error.</p>
<p>This will not word-wrap the string; you'll get a surface with a single line of text, as long as the string requires. You can use</p>
<p><b>TTF_RenderText_LCD_Wrapped</b> () instead if you need to wrap the output to multiple lines.</p>
<p>This will not wrap on newline characters.</p>
<p>You can render at other quality levels with</p>
<p><b>TTF_RenderText_Solid</b> ,</p>
<p><b>TTF_RenderText_Shaded</b> , and</p>
<p><b>TTF_RenderText_Blended</b> .</p>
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
<dt><i>bg</i></dt> 
<dd>the background color for the text.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new 32-bit, ARGB surface, or NULL if there was an error.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_RenderText_Blended</b>(3), <b>•</b>(3), <b>TTF_RenderText_LCD_Wrapped</b>(3), <b>•</b>(3), <b>TTF_RenderText_Shaded</b>(3), <b>•</b>(3), <b>TTF_RenderText_Solid</b>(3)</p>
