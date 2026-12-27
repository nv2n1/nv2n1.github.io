---
title: "SDL_sscanf(3)"
name: "sdl_sscanf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sscanf/"
description: "SDL_sscanf – This works exactly like sscanf() but doesn't require access to a C runtime."
---

<p>SDL_sscanf – This works exactly like sscanf() but doesn't require access to a C runtime.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_sscanf(const char *text, const char *fmt, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Scan a string, matching a format string, converting each '%' item and storing it to pointers provided through variable arguments.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the string to scan. Must not be NULL.</dd> 
<dt><i>fmt</i></dt> 
<dd>a printf-style format string. Must not be NULL.</dd> 
<dt><i>...</i></dt> 
<dd>a list of pointers to values to be filled in with scanned items.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of items that matched the format string.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
