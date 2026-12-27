---
title: "SDL_wcsdup(3)"
name: "sdl_wcsdup"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_wcsdup/"
description: "SDL_wcsdup – Allocate a copy of a wide string."
---

<p>SDL_wcsdup – Allocate a copy of a wide string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
wchar_t * SDL_wcsdup(const wchar_t *wstr);</code></pre><h2>DESCRIPTION</h2>
<p>This allocates enough space for a null-terminated copy of <b>wstr</b>, using <b>SDL_malloc</b>, and then makes a copy of the string into this space.</p>
<p>The returned string is owned by the caller, and should be passed to <b>SDL_free</b> when no longer needed.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>wstr</i></dt> 
<dd>the string to copy.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the newly-allocated wide string.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
