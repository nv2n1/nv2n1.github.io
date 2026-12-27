---
title: "SDL_strtoull(3)"
name: "sdl_strtoull"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strtoull/"
description: "SDL_strtoull – Parse an unsigned long long from a string."
---

<p>SDL_strtoull – Parse an <b>unsigned long long</b> from a string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
unsigned long long SDL_strtoull(const char *str, char **endp, int base);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>str</b> starts with whitespace, then those whitespace characters are skipped before attempting to parse the number.</p>
<p>If the parsed number does not fit inside an <b>unsigned long long</b>, the result is clamped to the maximum representable <b>unsigned long long</b> value.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>The null-terminated string to read. Must not be NULL.</dd> 
<dt><i>endp</i></dt> 
<dd>If not NULL, the address of the first invalid character (i.e. the next character after the parsed number) will be written to this pointer.</dd> 
<dt><i>base</i></dt> 
<dd>The base of the integer to read. Supported values are 0 and 2 to 36 inclusive. If 0, the base will be inferred from the number's prefix (0x for hexadecimal, 0 for octal, decimal otherwise).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the parsed <b>unsigned long long</b>, or 0 if no number could be parsed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_atoi</b>(3), <b>SDL_atof</b>(3), <b>SDL_strtol</b>(3), <b>SDL_strtoll</b>(3), <b>SDL_strtoul</b>(3), <b>SDL_strtod</b>(3), <b>SDL_ulltoa</b>(3)</p>
