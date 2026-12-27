---
title: "SDL_asprintf(3)"
name: "sdl_asprintf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_asprintf/"
description: "SDL_asprintf – This works exactly like asprintf() but doesn't require access to a C runtime."
---

<p>SDL_asprintf – This works exactly like asprintf() but doesn't require access to a C runtime.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_asprintf(char **strp, const char *fmt, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Functions identically to <b>SDL_snprintf</b>(), except it allocates a buffer large enough to hold the output string on behalf of the caller.</p>
<p>On success, this function returns the number of bytes (not characters) comprising the output string, not counting the null-terminator character, and sets <b>*strp</b> to the newly-allocated string.</p>
<p>On error, this function returns a negative number, and the value of <b>*strp</b> is undefined.</p>
<p>The returned string is owned by the caller, and should be passed to <b>SDL_free</b> when no longer needed.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>strp</i></dt> 
<dd>on output, is set to the new string. Must not be NULL.</dd> 
<dt><i>fmt</i></dt> 
<dd>a printf-style format string. Must not be NULL.</dd> 
<dt><i>...</i></dt> 
<dd>a list of values to be used with the format string.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes in the newly-allocated string, not counting the null-terminator char, or a negative value on error.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
