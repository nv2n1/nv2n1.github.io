---
title: "SDL_PutAudioStreamDataNoCopy(3)"
name: "sdl_putaudiostreamdatanocopy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_putaudiostreamdatanocopy/"
description: "SDL_PutAudioStreamDataNoCopy – Add external data to an audio stream without copying it."
---

<p>SDL_PutAudioStreamDataNoCopy – Add external data to an audio stream without copying it.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_PutAudioStreamDataNoCopy(SDL_AudioStream *stream, const void *buf, int len, SDL_AudioStreamDataCompleteCallback callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>Unlike <b>SDL_PutAudioStreamData</b>(), this function does not make a copy of the provided data, instead storing the provided pointer. This means that the put operation does not need to allocate and copy the data, but the original data must remain available until the stream is done with it, either by being read from the stream in its entirety, or a call to <b>SDL_ClearAudioStream</b>() or <b>SDL_DestroyAudioStream</b>().</p>
<p>The data must match the format/channels/samplerate specified in the latest call to <b>SDL_SetAudioStreamFormat</b>, or the format specified when creating the stream if it hasn't been changed.</p>
<p>An optional callback may be provided, which is called when the stream no longer needs the data. Once this callback fires, the stream will not access the data again. This callback will fire for any reason the data is no longer needed, including clearing or destroying the stream.</p>
<p>Note that there is still an allocation to store tracking information, so this function is more efficient for larger blocks of data. If you're planning to put a few samples at a time, it will be more efficient to use <b>SDL_PutAudioStreamData</b>(), which allocates and buffers in blocks.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the stream the audio data is being added to.</dd> 
<dt><i>buf</i></dt> 
<dd>a pointer to the audio data to add.</dd> 
<dt><i>len</i></dt> 
<dd>the number of bytes to add to the stream.</dd> 
<dt><i>callback</i></dt> 
<dd>the callback function to call when the data is no longer needed by the stream. May be NULL.</dd> 
<dt><i>userdata</i></dt> 
<dd>an opaque pointer provided to the callback for its own personal use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, but if the stream has a callback set, the caller might need to manage extra locking.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ClearAudioStream</b>(3), <b>SDL_FlushAudioStream</b>(3), <b>SDL_GetAudioStreamData</b>(3), <b>SDL_GetAudioStreamQueued</b>(3)</p>
