---
title: "SDL_AUDIO_MASK_SIGNED(3)"
name: "sdl_audio_mask_signed"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audio_mask_signed/"
description: "SDL_AUDIO_MASK_SIGNED – Mask of bits in an SDL_AudioFormat that contain the signed data flag."
---

<p>SDL_AUDIO_MASK_SIGNED – Mask of bits in an <b>SDL_AudioFormat</b> that contain the signed data flag.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
#define SDL_AUDIO_MASK_SIGNED        (1u&lt;&lt;15)</code></pre><h2>DESCRIPTION</h2>
<p>Generally one should use <b>SDL_AUDIO_ISSIGNED</b> instead of this macro directly.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
