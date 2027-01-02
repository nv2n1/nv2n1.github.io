---
title: "TTF_DrawSurfaceText(3)"
name: "ttf_drawsurfacetext"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_drawsurfacetext/"
description: "TTF_DrawSurfaceText – Draw text to an SDL surface."
---

<p>TTF_DrawSurfaceText – Draw text to an SDL surface.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_DrawSurfaceText(TTF_Text *text, int x, int y, SDL_Surface *surface);</code></pre><h2>DESCRIPTION</h2>
<p><b>text</b> must have been created using a <b>TTF_TextEngine</b> <br/> from</p>
<p><b>TTF_CreateSurfaceTextEngine</b> ().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the text to draw.</dd> 
<dt><i>x</i></dt> 
<dd>the x coordinate in pixels, positive from the left edge towards the right.</dd> 
<dt><i>y</i></dt> 
<dd>the y coordinate in pixels, positive from the top edge towards the bottom.</dd> 
<dt><i>surface</i></dt> 
<dd>the surface to draw on.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_CreateSurfaceTextEngine</b>(3), <b>•</b>(3), <b>TTF_CreateText</b>(3)</p>
