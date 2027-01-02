---
title: "TTF_FontIsFixedWidth(3)"
name: "ttf_fontisfixedwidth"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_fontisfixedwidth/"
description: "TTF_FontIsFixedWidth – Query whether a font is fixed-width."
---

<p>TTF_FontIsFixedWidth – Query whether a font is fixed-width.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_FontIsFixedWidth(const TTF_Font *font);</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;fixed-width&quot; font means all glyphs are the same width across; a lowercase 'i' will be the same size across as a capital 'W', for example. This is common for terminals and text editors, and other apps that treat text as a grid. Most other things (WYSIWYG word processors, web pages, etc) are more likely to not be fixed-width in most cases.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the font is fixed-width, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
