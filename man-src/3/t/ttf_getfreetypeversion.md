---
title: "TTF_GetFreeTypeVersion(3)"
name: "ttf_getfreetypeversion"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfreetypeversion/"
description: "TTF_GetFreeTypeVersion – Query the version of the FreeType library in use."
---

<p>TTF_GetFreeTypeVersion – Query the version of the FreeType library in use.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_GetFreeTypeVersion(int *major, int *minor, int *patch);</code></pre><h2>DESCRIPTION</h2>
<p><b>TTF_Init</b> () should be called before calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>major</i></dt> 
<dd>to be filled in with the major version number. Can be NULL.</dd> 
<dt><i>minor</i></dt> 
<dd>to be filled in with the minor version number. Can be NULL.</dd> 
<dt><i>patch</i></dt> 
<dd>to be filled in with the param version number. Can be NULL.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_Init</b>(3)</p>
