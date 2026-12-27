---
title: "SDL_INVALID_UNICODE_CODEPOINT(3)"
name: "sdl_invalid_unicode_codepoint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_invalid_unicode_codepoint/"
description: "SDL_INVALID_UNICODE_CODEPOINT – The Unicode REPLACEMENT CHARACTER codepoint."
---

<p>SDL_INVALID_UNICODE_CODEPOINT – The Unicode REPLACEMENT CHARACTER codepoint.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_INVALID_UNICODE_CODEPOINT 0xFFFD</code></pre><h2>DESCRIPTION</h2>
<p><b>SDL_StepUTF8</b>() and <b>SDL_StepBackUTF8</b>() report this codepoint when they encounter a UTF-8 string with encoding errors.</p>
<p>This tends to render as something like a question mark in most places.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StepBackUTF8</b>(3), <b>SDL_StepUTF8</b>(3)</p>
