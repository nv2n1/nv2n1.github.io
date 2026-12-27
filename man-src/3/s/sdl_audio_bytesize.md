---
title: "SDL_AUDIO_BYTESIZE(3)"
name: "sdl_audio_bytesize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audio_bytesize/"
description: "SDL_AUDIO_BYTESIZE – Retrieve the size, in bytes, from an SDL_AudioFormat."
---

<p>SDL_AUDIO_BYTESIZE – Retrieve the size, in bytes, from an <b>SDL_AudioFormat</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
#define SDL_AUDIO_BYTESIZE(x)        (SDL_AUDIO_BITSIZE(x) / 8)</code></pre><h2>DESCRIPTION</h2>
<p>For example, <b>SDL_AUDIO_BYTESIZE(SDL_AUDIO_S16)</b> returns 2.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>an <b>SDL_AudioFormat</b> value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns data size in bytes.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
