---
title: "SDL_UCS4ToUTF8(3)"
name: "sdl_ucs4toutf8"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ucs4toutf8/"
description: "SDL_UCS4ToUTF8 – Convert a single Unicode codepoint to UTF-8."
---

<p>SDL_UCS4ToUTF8 – Convert a single Unicode codepoint to UTF-8.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
char * SDL_UCS4ToUTF8(Uint32 codepoint, char *dst);</code></pre><h2>DESCRIPTION</h2>
<p>The buffer pointed to by <b>dst</b> must be at least 4 bytes long, as this function may generate between 1 and 4 bytes of output.</p>
<p>This function returns the first byte _after_ the newly-written UTF-8 sequence, which is useful for encoding multiple codepoints in a loop, or knowing where to write a NULL-terminator character to end the string (in either case, plan to have a buffer of _more_ than 4 bytes!).</p>
<p>If <b>codepoint</b> is an invalid value (outside the Unicode range, or a UTF-16 surrogate value, etc), this will use U+FFFD (REPLACEMENT CHARACTER) for the codepoint instead, and not set an error.</p>
<p>If <b>dst</b> is NULL, this returns NULL immediately without writing to the pointer and without setting an error.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>codepoint</i></dt> 
<dd>a Unicode codepoint to convert to UTF-8.</dd> 
<dt><i>dst</i></dt> 
<dd>the location to write the encoded UTF-8. Must point to at least 4 bytes!</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the first byte past the newly-written UTF-8 sequence.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
