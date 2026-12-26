---
title: "sdl_mixaudio(3)"
name: "sdl_mixaudio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mixaudio/"
description: "SDL_MixAudio – Mix audio data in a specified format."
---

<p>SDL_MixAudio – Mix audio data in a specified format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_MixAudio(Uint8 *dst, const Uint8 *src, SDL_AudioFormat format, Uint32 len, float volume);</code></pre><h2>DESCRIPTION</h2>
<p>This takes an audio buffer <b>src</b> of <b>len</b> bytes of <b>format</b> data and mixes it into <b>dst</b>, performing addition, volume adjustment, and overflow clipping. The buffer pointed to by <b>dst</b> must also be <b>len</b> bytes of <b>format</b> data.</p>
<p>This is provided for convenience -- you can mix your own audio data.</p>
<p>Do not use this function for mixing together more than two streams of sample data. The output from repeated application of this function may be distorted by clipping, because there is no accumulator with greater range than the input (not to mention this being an inefficient way of doing it).</p>
<p>It is a common misconception that this function is required to write audio data to an output stream in an audio callback. While you can do that, <b>SDL_MixAudio</b>() is really only needed when you're mixing a single audio stream with a volume adjustment.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>the destination for the mixed audio.</dd> 
<dt><i>src</i></dt> 
<dd>the source audio buffer to be mixed.</dd> 
<dt><i>format</i></dt> 
<dd>the <b>SDL_AudioFormat</b> structure representing the desired audio format.</dd> 
<dt><i>len</i></dt> 
<dd>the length of the audio buffer in bytes.</dd> 
<dt><i>volume</i></dt> 
<dd>ranges from 0.0 - 1.0, and should be set to 1.0 for full audio volume.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
