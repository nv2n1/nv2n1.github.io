---
title: "SDL_PutAudioStreamData(3)"
name: "sdl_putaudiostreamdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_putaudiostreamdata/"
description: "SDL_PutAudioStreamData – Add data to the stream."
---

<p>SDL_PutAudioStreamData – Add data to the stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_PutAudioStreamData(SDL_AudioStream *stream, const void *buf, int len);</code></pre><h2>DESCRIPTION</h2>
<p>This data must match the format/channels/samplerate specified in the latest call to <b>SDL_SetAudioStreamFormat</b>, or the format specified when creating the stream if it hasn't been changed.</p>
<p>Note that this call simply copies the unconverted data for later. This is different than SDL2, where data was converted during the Put call and the Get call would just dequeue the previously-converted data.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the stream the audio data is being added to.</dd> 
<dt><i>buf</i></dt> 
<dd>a pointer to the audio data to add.</dd> 
<dt><i>len</i></dt> 
<dd>the number of bytes to write to the stream.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, but if the stream has a callback set, the caller might need to manage extra locking.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ClearAudioStream</b>(3), <b>SDL_FlushAudioStream</b>(3), <b>SDL_GetAudioStreamData</b>(3), <b>SDL_GetAudioStreamQueued</b>(3)</p>
