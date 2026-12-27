---
title: "SDL_strdup(3)"
name: "sdl_strdup"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strdup/"
description: "SDL_strdup – Allocate a copy of a string."
---

<p>SDL_strdup – Allocate a copy of a string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
char * SDL_strdup(const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>This allocates enough space for a null-terminated copy of <b>str</b>, using <b>SDL_malloc</b>, and then makes a copy of the string into this space.</p>
<p>The returned string is owned by the caller, and should be passed to <b>SDL_free</b> when no longer needed.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>the string to copy.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the newly-allocated string.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
