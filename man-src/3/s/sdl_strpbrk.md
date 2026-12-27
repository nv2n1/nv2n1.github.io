---
title: "SDL_strpbrk(3)"
name: "sdl_strpbrk"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strpbrk/"
description: "SDL_strpbrk – Searches a string for the first occurrence of any character contained in a breakset, and returns a pointer from the string to that character."
---

<p>SDL_strpbrk – Searches a string for the first occurrence of any character contained in a breakset, and returns a pointer from the string to that character.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
char * SDL_strpbrk(const char *str, const char *breakset);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>The null-terminated string to be searched. Must not be NULL, and must not overlap with <b>breakset</b>.  </dd> 
<dt><i>breakset</i></dt> 
<dd>A null-terminated string containing the list of characters to look for. Must not be NULL, and must not overlap with <b>str</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns A pointer to the location, in str, of the first occurrence of a character present in the breakset, or NULL if none is found.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
