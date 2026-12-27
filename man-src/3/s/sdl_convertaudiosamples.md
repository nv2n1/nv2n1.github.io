---
title: "SDL_ConvertAudioSamples(3)"
name: "sdl_convertaudiosamples"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_convertaudiosamples/"
description: "SDL_ConvertAudioSamples – Convert some audio data of one format to another format."
---

<p>SDL_ConvertAudioSamples – Convert some audio data of one format to another format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_ConvertAudioSamples(const SDL_AudioSpec *src_spec, const Uint8 *src_data, int src_len, const SDL_AudioSpec *dst_spec, Uint8 **dst_data, int *dst_len);</code></pre><h2>DESCRIPTION</h2>
<p>Please note that this function is for convenience, but should not be used to resample audio in blocks, as it will introduce audio artifacts on the boundaries. You should only use this function if you are converting audio data in its entirety in one call. If you want to convert audio in smaller chunks, use an <b>SDL_AudioStream</b>, which is designed for this situation.</p>
<p>Internally, this function creates and destroys an <b>SDL_AudioStream</b> on each use, so it's also less efficient than using one directly, if you need to convert multiple times.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src_spec</i></dt> 
<dd>the format details of the input audio.</dd> 
<dt><i>src_data</i></dt> 
<dd>the audio data to be converted.</dd> 
<dt><i>src_len</i></dt> 
<dd>the len of src_data.</dd> 
<dt><i>dst_spec</i></dt> 
<dd>the format details of the output audio.</dd> 
<dt><i>dst_data</i></dt> 
<dd>will be filled with a pointer to converted audio data, which should be freed with <b>SDL_free</b>(). On error, it will be NULL.</dd> 
<dt><i>dst_len</i></dt> 
<dd>will be filled with the len of dst_data.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
