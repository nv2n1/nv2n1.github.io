---
title: "SDL_AUDIO_ISLITTLEENDIAN(3)"
name: "sdl_audio_islittleendian"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audio_islittleendian/"
description: "SDL_AUDIO_ISLITTLEENDIAN – Determine if an SDL_AudioFormat represents littleendian data."
---

<p>SDL_AUDIO_ISLITTLEENDIAN – Determine if an <b>SDL_AudioFormat</b> represents littleendian data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
#define SDL_AUDIO_ISLITTLEENDIAN(x)  (!SDL_AUDIO_ISBIGENDIAN(x))</code></pre><h2>DESCRIPTION</h2>
<p>For example, <b>SDL_AUDIO_ISLITTLEENDIAN(SDL_AUDIO_S16BE)</b> returns 0.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>an <b>SDL_AudioFormat</b> value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns non-zero if format is littleendian, zero otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
