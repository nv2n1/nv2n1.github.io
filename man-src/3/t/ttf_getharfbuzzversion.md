---
title: "TTF_GetHarfBuzzVersion(3)"
name: "ttf_getharfbuzzversion"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getharfbuzzversion/"
description: "TTF_GetHarfBuzzVersion – Query the version of the HarfBuzz library in use."
---

<p>TTF_GetHarfBuzzVersion – Query the version of the HarfBuzz library in use.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_GetHarfBuzzVersion(int *major, int *minor, int *patch);</code></pre><h2>DESCRIPTION</h2>
<p>If HarfBuzz is not available, the version reported is 0.0.0.</p>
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
