---
title: "SDL_GetAudioStreamData(3)"
name: "sdl_getaudiostreamdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudiostreamdata/"
description: "SDL_GetAudioStreamData – Get converted/resampled data from the stream."
---

<p>SDL_GetAudioStreamData – Get converted/resampled data from the stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
int SDL_GetAudioStreamData(SDL_AudioStream *stream, void *buf, int len);</code></pre><h2>DESCRIPTION</h2>
<p>The input/output data format/channels/samplerate is specified when creating the stream, and can be changed after creation by calling <b>SDL_SetAudioStreamFormat</b>.</p>
<p>Note that any conversion and resampling necessary is done during this call, and <b>SDL_PutAudioStreamData</b> simply queues unconverted data for later. This is different than SDL2, where that work was done while inputting new data to the stream and requesting the output just copied the converted data.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the stream the audio is being requested from.</dd> 
<dt><i>buf</i></dt> 
<dd>a buffer to fill with audio data.</dd> 
<dt><i>len</i></dt> 
<dd>the maximum number of bytes to fill.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes read from the stream or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, but if the stream has a callback set, the caller might need to manage extra locking.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ClearAudioStream</b>(3), <b>SDL_GetAudioStreamAvailable</b>(3), <b>SDL_PutAudioStreamData</b>(3)</p>
