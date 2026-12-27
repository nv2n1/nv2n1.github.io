---
title: "SDL_iconv_utf8_locale(3)"
name: "sdl_iconv_utf8_locale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iconv_utf8_locale/"
description: "SDL_iconv_utf8_locale – Convert a UTF-8 string to the current locale's character encoding."
---

<p>SDL_iconv_utf8_locale – Convert a UTF-8 string to the current locale's character encoding.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_iconv_utf8_locale(S)    SDL_iconv_string("", "UTF-8", S, SDL_strlen(S)+1)</code></pre><h2>DESCRIPTION</h2>
<p>This is a helper macro that might be more clear than calling <b>SDL_iconv_string</b> directly. However, it double-evaluates its parameter, so do not use an expression with side-effects here.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>S</i></dt> 
<dd>the string to convert.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new string, converted to the new encoding, or NULL on error.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
