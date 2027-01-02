---
title: "MIX_LoadRawAudio(3)"
name: "mix_loadrawaudio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_loadrawaudio/"
description: "MIX_LoadRawAudio – Load raw PCM data from a memory buffer."
---

<p>MIX_LoadRawAudio – Load raw PCM data from a memory buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Audio * MIX_LoadRawAudio(MIX_Mixer *mixer, const void *data, size_t datalen, const SDL_AudioSpec *spec);</code></pre><h2>DESCRIPTION</h2>
<p>There are other options for _streaming_ raw PCM: an SDL_AudioStream can be connected to a track, as can an SDL_IOStream, and will read from those sources on-demand when it is time to mix the audio. This function is useful for loading static audio data that is meant to be played multiple times.</p>
<p>This function will load the raw data in its entirety and cache it in RAM, allocating a copy. If the original data will outlive the created <b>MIX_Audio</b>, you can use <b>MIX_LoadRawAudioNoCopy</b>() to avoid extra allocations and copies.</p>
<p><b>MIX_Audio</b> objects can be shared between multiple mixers. The <b>mixer</b> parameter just suggests the most likely mixer to use this audio, in case some optimization might be applied, but this is not required, and a NULL mixer may be specified.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>a mixer this audio is intended to be used with. May be NULL.</dd> 
<dt><i>data</i></dt> 
<dd>the raw PCM data to load.</dd> 
<dt><i>datalen</i></dt> 
<dd>the size, in bytes, of the raw PCM data.</dd> 
<dt><i>spec</i></dt> 
<dd>what format the raw data is in.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an audio object that can be used to make sound on a mixer, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_DestroyAudio</b>(3), <b>MIX_SetTrackAudio</b>(3), <b>MIX_LoadRawAudio_IO</b>(3), <b>MIX_LoadRawAudioNoCopy</b>(3), <b>MIX_LoadAudio_IO</b>(3)</p>
