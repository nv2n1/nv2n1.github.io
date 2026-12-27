---
title: "SDL_strtod(3)"
name: "sdl_strtod"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strtod/"
description: "SDL_strtod – Parse a double from a string."
---

<p>SDL_strtod – Parse a <b>double</b> from a string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
double SDL_strtod(const char *str, char **endp);</code></pre><h2>DESCRIPTION</h2>
<p>This function makes fewer guarantees than the C runtime <b>strtod</b>:</p>
<p>• Only decimal notation is guaranteed to be supported. The handling of scientific and hexadecimal notation is unspecified.</p>
<p>• Whether or not INF and NAN can be parsed is unspecified.</p>
<p>• The precision of the result is unspecified.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>the null-terminated string to read. Must not be NULL.</dd> 
<dt><i>endp</i></dt> 
<dd>if not NULL, the address of the first invalid character (i.e. the next character after the parsed number) will be written to this pointer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the parsed <b>double</b>, or 0 if no number could be parsed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_atoi</b>(3), <b>SDL_atof</b>(3), <b>SDL_strtol</b>(3), <b>SDL_strtoll</b>(3), <b>SDL_strtoul</b>(3), <b>SDL_strtoull</b>(3)</p>
