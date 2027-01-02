---
title: "MIX_LoadAudioNoCopy(3)"
name: "mix_loadaudionocopy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_loadaudionocopy/"
description: "MIX_LoadAudioNoCopy – Load audio for playback from a memory buffer without making a copy."
---

<p>MIX_LoadAudioNoCopy – Load audio for playback from a memory buffer without making a copy.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Audio * MIX_LoadAudioNoCopy(MIX_Mixer *mixer, const void *data, size_t datalen, bool free_when_done);</code></pre><h2>DESCRIPTION</h2>
<p>When loading audio through most other LoadAudio functions, the data will be cached fully in RAM in its original data format, for decoding on-demand. This function does most of the same work as those functions, but instead uses a buffer of memory provided by the app that it does not make a copy of.</p>
<p>This buffer must live for the entire time the returned <b>MIX_Audio</b> lives, as the mixer will access the buffer whenever it needs to mix more data.</p>
<p>This function is meant to maximize efficiency: if the data is already in memory and can remain there, don't copy it. This data can be in any supported audio file format (WAV, MP3, etc); it will be decoded on the fly while mixing. Unlike <b>MIX_LoadAudio</b>(), there is no <b>predecode</b> option offered here, as this is meant to optimize for data that's already in memory and intends to exist there for significant time; since predecoding would only need the file format data once, upfront, one could simply wrap it in SDL_CreateIOFromConstMem() and pass that to <b>MIX_LoadAudio_IO</b>().</p>
<p><b>MIX_Audio</b> objects can be shared between multiple mixers. The <b>mixer</b> parameter just suggests the most likely mixer to use this audio, in case some optimization might be applied, but this is not required, and a NULL mixer may be specified.</p>
<p>If <b>free_when_done</b> is true, SDL_mixer will call <b>SDL_free(data)</b> when the returned <b>MIX_Audio</b> is eventually destroyed. This can be useful when the data is not static, but rather loaded elsewhere for this specific <b>MIX_Audio</b> and simply wants to avoid the extra copy.</p>
<p>As audio format information is obtained from the file format metadata, this isn't useful for raw PCM data; in that case, use <b>MIX_LoadRawAudioNoCopy</b>() instead, which offers an SDL_AudioSpec.</p>
<p>Once a <b>MIX_Audio</b> is created, it can be assigned to a <b>MIX_Track</b> with <b>MIX_SetTrackAudio</b>(), or played without any management with <b>MIX_PlayAudio</b>().</p>
<p>When done with a <b>MIX_Audio</b>, it can be freed with <b>MIX_DestroyAudio</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>a mixer this audio is intended to be used with. May be NULL.</dd> 
<dt><i>data</i></dt> 
<dd>the buffer where the audio data lives.</dd> 
<dt><i>datalen</i></dt> 
<dd>the size, in bytes, of the buffer.</dd> 
<dt><i>free_when_done</i></dt> 
<dd>if true, <b>data</b> will be given to SDL_free() when the <b>MIX_Audio</b> is destroyed.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an audio object that can be used to make sound on a mixer, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_DestroyAudio</b>(3), <b>MIX_SetTrackAudio</b>(3), <b>MIX_LoadRawAudioNoCopy</b>(3), <b>MIX_LoadAudio_IO</b>(3)</p>
