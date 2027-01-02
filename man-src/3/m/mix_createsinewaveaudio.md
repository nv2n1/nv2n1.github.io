---
title: "MIX_CreateSineWaveAudio(3)"
name: "mix_createsinewaveaudio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_createsinewaveaudio/"
description: "MIX_CreateSineWaveAudio – Create a MIX_Audio that generates a sinewave."
---

<p>MIX_CreateSineWaveAudio – Create a <b>MIX_Audio</b> that generates a sinewave.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Audio * MIX_CreateSineWaveAudio(MIX_Mixer *mixer, int hz, float amplitude, Sint64 ms);</code></pre><h2>DESCRIPTION</h2>
<p>This is useful just to have _something_ to play, perhaps for testing or debugging purposes.</p>
<p>You specify its frequency in Hz (determines the pitch of the sinewave's audio) and amplitude (determines the volume of the sinewave: 1.0f is very loud, 0.0f is silent).</p>
<p>A number of milliseconds of audio to generate can be specified. Specifying a value less than zero will generate infinite audio (when assigned to a <b>MIX_Track</b>, the sinewave will play forever).</p>
<p><b>MIX_Audio</b> objects can be shared between multiple mixers. The <b>mixer</b> parameter just suggests the most likely mixer to use this audio, in case some optimization might be applied, but this is not required, and a NULL mixer may be specified.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>a mixer this audio is intended to be used with. May be NULL.</dd> 
<dt><i>hz</i></dt> 
<dd>the sinewave's frequency in Hz.</dd> 
<dt><i>amplitude</i></dt> 
<dd>the sinewave's amplitude from 0.0f to 1.0f.</dd> 
<dt><i>ms</i></dt> 
<dd>the maximum number of milliseconds of audio to generate, or less than zero to generate infinite audio.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an audio object that can be used to make sound on a mixer, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_DestroyAudio</b>(3), <b>MIX_SetTrackAudio</b>(3), <b>MIX_LoadAudio_IO</b>(3)</p>
