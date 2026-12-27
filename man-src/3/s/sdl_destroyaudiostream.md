---
title: "SDL_DestroyAudioStream(3)"
name: "sdl_destroyaudiostream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroyaudiostream/"
description: "SDL_DestroyAudioStream – Free an audio stream."
---

<p>SDL_DestroyAudioStream – Free an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
void SDL_DestroyAudioStream(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>This will release all allocated data, including any audio that is still queued. You do not need to manually clear the stream first.</p>
<p>If this stream was bound to an audio device, it is unbound during this call. If this stream was created with <b>SDL_OpenAudioDeviceStream</b>, the audio device that was opened alongside this stream's creation will be closed, too.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateAudioStream</b>(3)</p>
