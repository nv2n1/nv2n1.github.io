---
title: "SDL_PutAudioStreamPlanarData(3)"
name: "sdl_putaudiostreamplanardata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_putaudiostreamplanardata/"
description: "SDL_PutAudioStreamPlanarData – Add data to the stream with each channel in a separate array."
---

<p>SDL_PutAudioStreamPlanarData – Add data to the stream with each channel in a separate array.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_PutAudioStreamPlanarData(SDL_AudioStream *stream, const void * const *channel_buffers, int num_channels, int num_samples);</code></pre><h2>DESCRIPTION</h2>
<p>This data must match the format/channels/samplerate specified in the latest call to <b>SDL_SetAudioStreamFormat</b>, or the format specified when creating the stream if it hasn't been changed.</p>
<p>The data will be interleaved and queued. Note that <b>SDL_AudioStream</b> only operates on interleaved data, so this is simply a convenience function for easily queueing data from sources that provide separate arrays. There is no equivalent function to retrieve planar data.</p>
<p>The arrays in <b>channel_buffers</b> are ordered as they are to be interleaved; the first array will be the first sample in the interleaved data. Any individual array may be NULL; in this case, silence will be interleaved for that channel.</p>
<p><b>num_channels</b> specifies how many arrays are in <b>channel_buffers</b>. This can be used as a safety to prevent overflow, in case the stream format has changed elsewhere. If more channels are specified than the current input spec, they are ignored. If less channels are specified, the missing arrays are treated as if they are NULL (silence is written to those channels). If the count is -1, SDL will assume the array count matches the current input spec.</p>
<p>Note that <b>num_samples</b> is the number of _samples per array_. This can also be thought of as the number of _sample frames_ to be queued. A value of 1 with stereo arrays will queue two samples to the stream. This is different than <b>SDL_PutAudioStreamData</b>, which wants the size of a single array in bytes.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the stream the audio data is being added to.</dd> 
<dt><i>channel_buffers</i></dt> 
<dd>a pointer to an array of arrays, one array per channel.</dd> 
<dt><i>num_channels</i></dt> 
<dd>the number of arrays in <b>channel_buffers</b> or -1.</dd> 
<dt><i>num_samples</i></dt> 
<dd>the number of _samples_ per array to write to the stream.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, but if the stream has a callback set, the caller might need to manage extra locking.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ClearAudioStream</b>(3), <b>SDL_FlushAudioStream</b>(3), <b>SDL_GetAudioStreamData</b>(3), <b>SDL_GetAudioStreamQueued</b>(3)</p>
