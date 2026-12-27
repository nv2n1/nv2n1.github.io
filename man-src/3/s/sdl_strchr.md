---
title: "SDL_strchr(3)"
name: "sdl_strchr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strchr/"
description: "SDL_strchr – Search a string for the first instance of a specific byte."
---

<p>SDL_strchr – Search a string for the first instance of a specific byte.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
char * SDL_strchr(const char *str, int c);</code></pre><h2>DESCRIPTION</h2>
<p>The search ends once it finds the requested byte value, or a null terminator byte to end the string.</p>
<p>Note that this looks for _bytes_, not _characters_, so you cannot match against a Unicode codepoint &gt; 255, regardless of character encoding.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>the string to search. Must not be NULL.</dd> 
<dt><i>c</i></dt> 
<dd>the byte value to search for.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the first instance of <b>c</b> in the string, or NULL if not found.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
