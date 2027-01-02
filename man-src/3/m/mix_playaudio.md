---
title: "MIX_PlayAudio(3)"
name: "mix_playaudio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_playaudio/"
description: "MIX_PlayAudio – Play a MIX_Audio from start to finish without any management."
---

<p>MIX_PlayAudio – Play a <b>MIX_Audio</b> from start to finish without any management.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_PlayAudio(MIX_Mixer *mixer, MIX_Audio *audio);</code></pre><h2>DESCRIPTION</h2>
<p>This is what we term a &quot;fire-and-forget&quot; sound. Internally, SDL_mixer will manage a temporary track to mix the specified <b>MIX_Audio</b>, cleaning it up when complete. No options can be provided for how to do the mixing, like <b>MIX_PlayTrack</b>() offers, and since the track is not available to the caller, no adjustments can be made to mixing over time.</p>
<p>This is not the function to build an entire game of any complexity around, but it can be convenient to play simple, one-off sounds that can't be stopped early. An example would be a voice saying &quot;GAME OVER&quot; during an unpausable endgame sequence.</p>
<p>There are no limits to the number of fire-and-forget sounds that can mix at once (short of running out of memory), and SDL_mixer keeps an internal pool of temporary tracks it creates as needed and reuses when available.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer on which to play this audio.</dd> 
<dt><i>audio</i></dt> 
<dd>the audio input to play.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the track has begun mixing, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_PlayTrack</b>(3), <b>MIX_LoadAudio</b>(3)</p>
