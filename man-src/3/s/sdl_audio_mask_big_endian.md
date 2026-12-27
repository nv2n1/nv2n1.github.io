---
title: "SDL_AUDIO_MASK_BIG_ENDIAN(3)"
name: "sdl_audio_mask_big_endian"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audio_mask_big_endian/"
description: "SDL_AUDIO_MASK_BIG_ENDIAN – Mask of bits in an SDL_AudioFormat that contain the bigendian flag."
---

<p>SDL_AUDIO_MASK_BIG_ENDIAN – Mask of bits in an <b>SDL_AudioFormat</b> that contain the bigendian flag.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
#define SDL_AUDIO_MASK_BIG_ENDIAN    (1u&lt;&lt;12)</code></pre><h2>DESCRIPTION</h2>
<p>Generally one should use <b>SDL_AUDIO_ISBIGENDIAN</b> or <b>SDL_AUDIO_ISLITTLEENDIAN</b> instead of this macro directly.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
