---
title: "SDL_AUDIO_FRAMESIZE(3)"
name: "sdl_audio_framesize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audio_framesize/"
description: "SDL_AUDIO_FRAMESIZE – Calculate the size of each audio frame (in bytes) from an SDL_AudioSpec."
---

<p>SDL_AUDIO_FRAMESIZE – Calculate the size of each audio frame (in bytes) from an <b>SDL_AudioSpec</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
#define SDL_AUDIO_FRAMESIZE(x) (SDL_AUDIO_BYTESIZE((x).format) * (x).channels)</code></pre><h2>DESCRIPTION</h2>
<p>This reports on the size of an audio sample frame: stereo <b>Sint16</b> data (2 channels of 2 bytes each) would be 4 bytes per frame, for example.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>an <b>SDL_AudioSpec</b> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes used per sample frame.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
