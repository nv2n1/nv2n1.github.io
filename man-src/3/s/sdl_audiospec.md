---
title: "sdl_audiospec(3)"
name: "sdl_audiospec"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audiospec/"
description: "SDL_AudioSpec – Format specifier for audio data."
---

<p>SDL_AudioSpec – Format specifier for audio data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
typedef struct SDL_AudioSpec
{
    SDL_AudioFormat format;     /**&lt; Audio data format */
    int channels;               /**&lt; Number of channels: 1 mono, 2 stereo, etc */
    int freq;                   /**&lt; sample rate: sample frames per second */
} SDL_AudioSpec;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AudioFormat</b>(3type)</p>
