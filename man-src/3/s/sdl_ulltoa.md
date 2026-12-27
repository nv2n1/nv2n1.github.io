---
title: "SDL_ulltoa(3)"
name: "sdl_ulltoa"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ulltoa/"
description: "SDL_ulltoa – Convert an unsigned long long integer into a string."
---

<p>SDL_ulltoa – Convert an unsigned long long integer into a string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
char * SDL_ulltoa(unsigned long long value, char *str, int radix);</code></pre><h2>DESCRIPTION</h2>
<p>This requires a radix to specified for string format. Specifying 10 produces a decimal number, 16 hexadecimal, etc. Must be in the range of 2 to 36.</p>
<p>Note that this function will overflow a buffer if <b>str</b> is not large enough to hold the output! It may be safer to use <b>SDL_snprintf</b> to clamp output, or <b>SDL_asprintf</b> to allocate a buffer. Otherwise, it doesn't hurt to allocate much more space than you expect to use (and don't forget null terminator bytes, etc).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>value</i></dt> 
<dd>the unsigned long long integer to convert.</dd> 
<dt><i>str</i></dt> 
<dd>the buffer to write the string into.</dd> 
<dt><i>radix</i></dt> 
<dd>the radix to use for string generation.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>str</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_lltoa</b>(3), <b>SDL_uitoa</b>(3), <b>SDL_ultoa</b>(3)</p>
