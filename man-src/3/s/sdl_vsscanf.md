---
title: "SDL_vsscanf(3)"
name: "sdl_vsscanf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_vsscanf/"
description: "SDL_vsscanf – This works exactly like vsscanf() but doesn't require access to a C runtime."
---

<p>SDL_vsscanf – This works exactly like vsscanf() but doesn't require access to a C runtime.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_vsscanf(const char *text, const char *fmt, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p>Functions identically to <b>SDL_sscanf</b>(), except it takes a <b>va_list</b> instead of using <b>...</b> variable arguments.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the string to scan. Must not be NULL.</dd> 
<dt><i>fmt</i></dt> 
<dd>a printf-style format string. Must not be NULL.</dd> 
<dt><i>ap</i></dt> 
<dd>a <b>va_list</b> of pointers to values to be filled in with scanned items.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of items that matched the format string.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
