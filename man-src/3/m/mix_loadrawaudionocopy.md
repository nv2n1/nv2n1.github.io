---
title: "MIX_LoadRawAudioNoCopy(3)"
name: "mix_loadrawaudionocopy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_loadrawaudionocopy/"
description: "MIX_LoadRawAudioNoCopy – Load raw PCM data from a memory buffer without making a copy."
---

<p>MIX_LoadRawAudioNoCopy – Load raw PCM data from a memory buffer without making a copy.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Audio * MIX_LoadRawAudioNoCopy(MIX_Mixer *mixer, const void *data, size_t datalen, const SDL_AudioSpec *spec, bool free_when_done);</code></pre><h2>DESCRIPTION</h2>
<p>This buffer must live for the entire time the returned <b>MIX_Audio</b> lives, as the mixer will access the buffer whenever it needs to mix more data.</p>
<p>This function is meant to maximize efficiency: if the data is already in memory and can remain there, don't copy it. But it can also lead to some interesting tricks, like changing the buffer's contents to alter multiple playing tracks at once. (But, of course, be careful when being too clever.)</p>
<p><b>MIX_Audio</b> objects can be shared between multiple mixers. The <b>mixer</b> parameter just suggests the most likely mixer to use this audio, in case some optimization might be applied, but this is not required, and a NULL mixer may be specified.</p>
<p>If <b>free_when_done</b> is true, SDL_mixer will call <b>SDL_free(data)</b> when the returned <b>MIX_Audio</b> is eventually destroyed. This can be useful when the data is not static, but rather composed dynamically for this specific <b>MIX_Audio</b> and simply wants to avoid the extra copy.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>a mixer this audio is intended to be used with. May be NULL.</dd> 
<dt><i>data</i></dt> 
<dd>the buffer where the raw PCM data lives.</dd> 
<dt><i>datalen</i></dt> 
<dd>the size, in bytes, of the buffer.</dd> 
<dt><i>spec</i></dt> 
<dd>what format the raw data is in.</dd> 
<dt><i>free_when_done</i></dt> 
<dd>if true, <b>data</b> will be given to SDL_free() when the <b>MIX_Audio</b> is destroyed.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an audio object that can be used to make sound on a mixer, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_DestroyAudio</b>(3), <b>MIX_SetTrackAudio</b>(3), <b>MIX_LoadRawAudio</b>(3), <b>MIX_LoadRawAudio_IO</b>(3), <b>MIX_LoadAudio_IO</b>(3)</p>
