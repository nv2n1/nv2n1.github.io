---
title: "MIX_LoadRawAudio_IO(3)"
name: "mix_loadrawaudio_io"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_loadrawaudio_io/"
description: "MIX_LoadRawAudio_IO – Load raw PCM data from an SDL_IOStream."
---

<p>MIX_LoadRawAudio_IO – Load raw PCM data from an SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Audio * MIX_LoadRawAudio_IO(MIX_Mixer *mixer, SDL_IOStream *io, const SDL_AudioSpec *spec, bool closeio);</code></pre><h2>DESCRIPTION</h2>
<p>There are other options for _streaming_ raw PCM: an SDL_AudioStream can be connected to a track, as can an SDL_IOStream, and will read from those sources on-demand when it is time to mix the audio. This function is useful for loading static audio data that is meant to be played multiple times.</p>
<p>This function will load the raw data in its entirety and cache it in RAM.</p>
<p><b>MIX_Audio</b> objects can be shared between multiple mixers. The <b>mixer</b> parameter just suggests the most likely mixer to use this audio, in case some optimization might be applied, but this is not required, and a NULL mixer may be specified.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>a mixer this audio is intended to be used with. May be NULL.</dd> 
<dt><i>io</i></dt> 
<dd>the SDL_IOStream to load data from.</dd> 
<dt><i>spec</i></dt> 
<dd>what format the raw data is in.</dd> 
<dt><i>closeio</i></dt> 
<dd>true if SDL_mixer should close <b>io</b> before returning (success or failure).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an audio object that can be used to make sound on a mixer, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_DestroyAudio</b>(3), <b>MIX_SetTrackAudio</b>(3), <b>MIX_LoadRawAudio</b>(3), <b>MIX_LoadRawAudioNoCopy</b>(3), <b>MIX_LoadAudio_IO</b>(3)</p>
