---
title: "SDL_wcsstr(3)"
name: "sdl_wcsstr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_wcsstr/"
description: "SDL_wcsstr – Search a wide string for the first instance of a specific substring."
---

<p>SDL_wcsstr – Search a wide string for the first instance of a specific substring.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
wchar_t * SDL_wcsstr(const wchar_t *haystack, const wchar_t *needle);</code></pre><h2>DESCRIPTION</h2>
<p>The search ends once it finds the requested substring, or a null terminator byte to end the string.</p>
<p>Note that this looks for strings of _wide characters_, not _codepoints_, so it's legal to search for malformed and incomplete UTF-16 sequences.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>haystack</i></dt> 
<dd>the wide string to search. Must not be NULL.</dd> 
<dt><i>needle</i></dt> 
<dd>the wide string to search for. Must not be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the first instance of <b>needle</b> in the string, or NULL if not found.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
