---
title: "MIX_SetTrackAudio(3)"
name: "mix_settrackaudio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrackaudio/"
description: "MIX_SetTrackAudio – Set a MIX_Track's input to a MIX_Audio."
---

<p>MIX_SetTrackAudio – Set a <b>MIX_Track</b>'s input to a <b>MIX_Audio</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrackAudio(MIX_Track *track, MIX_Audio *audio);</code></pre><h2>DESCRIPTION</h2>
<p>A <b>MIX_Audio</b> is audio data stored in RAM (possibly still in a compressed form). One <b>MIX_Audio</b> can be assigned to multiple tracks at once.</p>
<p>Once a track has a valid input, it can start mixing sound by calling <b>MIX_PlayTrack</b>(), or possibly <b>MIX_PlayTag</b>().</p>
<p>Calling this function with a NULL audio input is legal, and removes any input from the track. If the track was currently playing, the next time the mixer runs, it'll notice this and mark the track as stopped, calling any assigned <b>MIX_TrackStoppedCallback</b>.</p>
<p>It is legal to change the input of a track while it's playing, however some states, like loop points, may cease to make sense with the new audio. In such a case, one can call <b>MIX_PlayTrack</b> again to adjust parameters.</p>
<p>The track will hold a reference to the provided <b>MIX_Audio</b>, so it is safe to call <b>MIX_DestroyAudio</b>() on it while the track is still using it. The track will drop its reference (and possibly free the resources) once it is no longer using the <b>MIX_Audio</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track on which to set a new audio input.</dd> 
<dt><i>audio</i></dt> 
<dd>the new audio input to set. May be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
