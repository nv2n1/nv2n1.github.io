---
title: "SDL_AUDIO_MASK_FLOAT(3)"
name: "sdl_audio_mask_float"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audio_mask_float/"
description: "SDL_AUDIO_MASK_FLOAT – Mask of bits in an SDL_AudioFormat that contain the floating point flag."
---

<p>SDL_AUDIO_MASK_FLOAT – Mask of bits in an <b>SDL_AudioFormat</b> that contain the floating point flag.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
#define SDL_AUDIO_MASK_FLOAT         (1u&lt;&lt;8)</code></pre><h2>DESCRIPTION</h2>
<p>Generally one should use <b>SDL_AUDIO_ISFLOAT</b> instead of this macro directly.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
