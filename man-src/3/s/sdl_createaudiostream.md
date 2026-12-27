---
title: "SDL_CreateAudioStream(3)"
name: "sdl_createaudiostream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createaudiostream/"
description: "SDL_CreateAudioStream – Create a new audio stream."
---

<p>SDL_CreateAudioStream – Create a new audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
SDL_AudioStream * SDL_CreateAudioStream(const SDL_AudioSpec *src_spec, const SDL_AudioSpec *dst_spec);</code></pre><h2>DESCRIPTION</h2>
<p>Note that <b>src_spec</b> or <b>dst_spec</b> may be NULL, but any attempts to put or get data from an audio stream will fail until it has valid specs assigned to both ends of the stream. Specs can be assigned later through <b>SDL_SetAudioStreamFormat</b>(), or binding the stream to an audio device (which will set the format of only the input or output, depending on what kind of device the stream was bound to).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src_spec</i></dt> 
<dd>the format details of the input audio. May be NULL.</dd> 
<dt><i>dst_spec</i></dt> 
<dd>the format details of the output audio. May be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new audio stream on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_PutAudioStreamData</b>(3), <b>SDL_GetAudioStreamData</b>(3), <b>SDL_GetAudioStreamAvailable</b>(3), <b>SDL_FlushAudioStream</b>(3), <b>SDL_ClearAudioStream</b>(3), <b>SDL_SetAudioStreamFormat</b>(3), <b>SDL_DestroyAudioStream</b>(3)</p>
