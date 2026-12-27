---
title: "SDL_CompareCallback(3)"
name: "sdl_comparecallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_comparecallback/"
description: "SDL_CompareCallback – A callback used with SDL sorting and binary search functions."
---

<p>SDL_CompareCallback – A callback used with SDL sorting and binary search functions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
typedef int (SDLCALL *SDL_CompareCallback)(const void *a, const void *b);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>a</i></dt> 
<dd>a pointer to the first element being compared.</dd> 
<dt><i>b</i></dt> 
<dd>a pointer to the second element being compared.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns -1 if <b>a</b> should be sorted before <b>b</b>, 1 if <b>b</b> should be sorted before <b>a</b>, 0 if they are equal. If two elements are equal, their order in the sorted array is undefined.</p>
 <h2>AVAILABILITY</h2>
<p>This callback is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_bsearch</b>(3), <b>SDL_qsort</b>(3)</p>
