---
title: "SDL_strnstr(3)"
name: "sdl_strnstr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strnstr/"
description: "SDL_strnstr – Search a string, up to n bytes, for the first instance of a specific substring."
---

<p>SDL_strnstr – Search a string, up to n bytes, for the first instance of a specific substring.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
char * SDL_strnstr(const char *haystack, const char *needle, size_t maxlen);</code></pre><h2>DESCRIPTION</h2>
<p>The search ends once it finds the requested substring, or a null terminator byte to end the string, or <b>maxlen</b> bytes have been examined. It is possible to use this function on a string without a null terminator.</p>
<p>Note that this looks for strings of _bytes_, not _characters_, so it's legal to search for malformed and incomplete UTF-8 sequences.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haystack</i></dt> 
<dd>the string to search. Must not be NULL.</dd> 
<dt><i>needle</i></dt> 
<dd>the string to search for. Must not be NULL.</dd> 
<dt><i>maxlen</i></dt> 
<dd>the maximum number of bytes to search in <b>haystack</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the first instance of <b>needle</b> in the string, or NULL if not found.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
