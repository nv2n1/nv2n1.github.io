---
title: "SDL_StepBackUTF8(3)"
name: "sdl_stepbackutf8"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_stepbackutf8/"
description: "SDL_StepBackUTF8 – Decode a UTF-8 string in reverse, one Unicode codepoint at a time."
---

<p>SDL_StepBackUTF8 – Decode a UTF-8 string in reverse, one Unicode codepoint at a time.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
Uint32 SDL_StepBackUTF8(const char *start, const char **pstr);</code></pre><h2>DESCRIPTION</h2>
<p>This will go to the start of the previous Unicode codepoint in the string, move <b>*pstr</b> to that location and return that codepoint.</p>
<p>If <b>*pstr</b> is already at the start of the string), it will not advance <b>*pstr</b> at all.</p>
<p>Generally this function is called in a loop until it returns zero, adjusting its parameter each iteration.</p>
<p>If an invalid UTF-8 sequence is encountered, this function returns <b>SDL_INVALID_UNICODE_CODEPOINT</b>.</p>
<p>Several things can generate invalid UTF-8 sequences, including overlong encodings, the use of UTF-16 surrogate values, and truncated data. Please refer to <br/> ⟨URL: ⟩ for details.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>start</i></dt> 
<dd>a pointer to the beginning of the UTF-8 string.</dd> 
<dt><i>pstr</i></dt> 
<dd>a pointer to a UTF-8 string pointer to be read and adjusted.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the previous Unicode codepoint in the string.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
