---
title: "SDL_SetAudioStreamFormat(3)"
name: "sdl_setaudiostreamformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setaudiostreamformat/"
description: "SDL_SetAudioStreamFormat – Change the input and output formats of an audio stream."
---

<p>SDL_SetAudioStreamFormat – Change the input and output formats of an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_SetAudioStreamFormat(SDL_AudioStream *stream, const SDL_AudioSpec *src_spec, const SDL_AudioSpec *dst_spec);</code></pre><h2>DESCRIPTION</h2>
<p>Future calls to and <b>SDL_GetAudioStreamAvailable</b> and <b>SDL_GetAudioStreamData</b> will reflect the new format, and future calls to <b>SDL_PutAudioStreamData</b> must provide data in the new input formats.</p>
<p>Data that was previously queued in the stream will still be operated on in the format that was current when it was added, which is to say you can put the end of a sound file in one format to a stream, change formats for the next sound file, and start putting that new data while the previous sound file is still queued, and everything will still play back correctly.</p>
<p>If a stream is bound to a device, then the format of the side of the stream bound to a device cannot be changed (src_spec for recording devices, dst_spec for playback devices). Attempts to make a change to this side will be ignored, but this will not report an error. The other side's format can be changed.</p>
<p><b>src_spec</b> and <b>dst_spec</b> may each be NULL; a NULL spec signals not to change the current format for that side of the stream.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the stream the format is being changed.</dd> 
<dt><i>src_spec</i></dt> 
<dd>the new format of the audio input; if NULL, it is not changed.</dd> 
<dt><i>dst_spec</i></dt> 
<dd>the new format of the audio output; if NULL, it is not changed.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, as it holds a stream-specific mutex while running.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAudioStreamFormat</b>(3), <b>SDL_SetAudioStreamFrequencyRatio</b>(3)</p>
