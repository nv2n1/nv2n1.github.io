---
title: "SDL_StepUTF8(3)"
name: "sdl_steputf8"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_steputf8/"
description: "SDL_StepUTF8 – Decode a UTF-8 string, one Unicode codepoint at a time."
---

<p>SDL_StepUTF8 – Decode a UTF-8 string, one Unicode codepoint at a time.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
Uint32 SDL_StepUTF8(const char **pstr, size_t *pslen);</code></pre><h2>DESCRIPTION</h2>
<p>This will return the first Unicode codepoint in the UTF-8 encoded string in <b>*pstr</b>, and then advance <b>*pstr</b> past any consumed bytes before returning.</p>
<p>It will not access more than <b>*pslen</b> bytes from the string. <b>*pslen</b> will be adjusted, as well, subtracting the number of bytes consumed.</p>
<p><b>pslen</b> is allowed to be NULL, in which case the string _must_ be NULL-terminated, as the function will blindly read until it sees the NULL char.</p>
<p>if <b>*pslen</b> is zero, it assumes the end of string is reached and returns a zero codepoint regardless of the contents of the string buffer.</p>
<p>If the resulting codepoint is zero (a NULL terminator), or <b>*pslen</b> is zero, it will not advance <b>*pstr</b> or <b>*pslen</b> at all.</p>
<p>Generally this function is called in a loop until it returns zero, adjusting its parameters each iteration.</p>
<p>If an invalid UTF-8 sequence is encountered, this function returns <b>SDL_INVALID_UNICODE_CODEPOINT</b> and advances the string/length by one byte (which is to say, a multibyte sequence might produce several <b>SDL_INVALID_UNICODE_CODEPOINT</b> returns before it syncs to the next valid UTF-8 sequence).</p>
<p>Several things can generate invalid UTF-8 sequences, including overlong encodings, the use of UTF-16 surrogate values, and truncated data. Please refer to <br/> ⟨URL: ⟩ for details.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>pstr</i></dt> 
<dd>a pointer to a UTF-8 string pointer to be read and adjusted.</dd> 
<dt><i>pslen</i></dt> 
<dd>a pointer to the number of bytes in the string, to be read and adjusted. NULL is allowed.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the first Unicode codepoint in the string.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
