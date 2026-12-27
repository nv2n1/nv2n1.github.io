---
title: "SDL_AUDIO_ISBIGENDIAN(3)"
name: "sdl_audio_isbigendian"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audio_isbigendian/"
description: "SDL_AUDIO_ISBIGENDIAN – Determine if an SDL_AudioFormat represents bigendian data."
---

<p>SDL_AUDIO_ISBIGENDIAN – Determine if an <b>SDL_AudioFormat</b> represents bigendian data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
#define SDL_AUDIO_ISBIGENDIAN(x)     ((x) &amp; SDL_AUDIO_MASK_BIG_ENDIAN)</code></pre><h2>DESCRIPTION</h2>
<p>For example, <b>SDL_AUDIO_ISBIGENDIAN(SDL_AUDIO_S16LE)</b> returns 0.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>an <b>SDL_AudioFormat</b> value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns non-zero if format is bigendian, zero otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
