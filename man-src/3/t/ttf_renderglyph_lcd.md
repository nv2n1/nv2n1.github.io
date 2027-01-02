---
title: "TTF_RenderGlyph_LCD(3)"
name: "ttf_renderglyph_lcd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_renderglyph_lcd/"
description: "TTF_RenderGlyph_LCD – Render a single UNICODE codepoint at LCD subpixel quality to a new ARGB surface."
---

<p>TTF_RenderGlyph_LCD – Render a single UNICODE codepoint at LCD subpixel quality to a new ARGB surface.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
SDL_Surface * TTF_RenderGlyph_LCD(TTF_Font *font, Uint32 ch, SDL_Color fg, SDL_Color bg);</code></pre><h2>DESCRIPTION</h2>
<p>This function will allocate a new 32-bit, ARGB surface, and render alpha-blended text using FreeType's LCD subpixel rendering. This function returns the new surface, or NULL if there was an error.</p>
<p>The glyph is rendered without any padding or centering in the X direction, and aligned normally in the Y direction.</p>
<p>You can render at other quality levels with</p>
<p><b>TTF_RenderGlyph_Solid</b> ,</p>
<p><b>TTF_RenderGlyph_Shaded</b> , and</p>
<p><b>TTF_RenderGlyph_Blended</b> .</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to render with.</dd> 
<dt><i>ch</i></dt> 
<dd>the codepoint to render.</dd> 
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
<p><b>•</b>(3), <b>TTF_RenderGlyph_Blended</b>(3), <b>•</b>(3), <b>TTF_RenderGlyph_Shaded</b>(3), <b>•</b>(3), <b>TTF_RenderGlyph_Solid</b>(3)</p>
