---
title: "TTF_OpenFontIO(3)"
name: "ttf_openfontio"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_openfontio/"
description: "TTF_OpenFontIO – Create a font from an SDL_IOStream, using a specified point size."
---

<p>TTF_OpenFontIO – Create a font from an SDL_IOStream, using a specified point size.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_Font * TTF_OpenFontIO(SDL_IOStream *src, bool closeio, float ptsize);</code></pre><h2>DESCRIPTION</h2>
<p>Some .fon fonts will have several sizes embedded in the file, so the point size becomes the index of choosing which size. If the value is too high, the last indexed size will be the default.</p>
<p>If <b>closeio</b> is true, <b>src</b> will be automatically closed once the font is closed. Otherwise you should keep <b>src</b> open until the font is closed.</p>
<p>When done with the returned <b>TTF_Font</b> , use</p>
<p><b>TTF_CloseFont</b> () to dispose of it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>an SDL_IOStream to provide a font file's data.</dd> 
<dt><i>closeio</i></dt> 
<dd>true to close <b>src</b> when the font is closed, false to leave it open.</dd> 
<dt><i>ptsize</i></dt> 
<dd>point size to use for the newly-opened font.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_Font</b> <br/> *) Returns a valid <b>TTF_Font</b> , or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_CloseFont</b>(3)</p>
