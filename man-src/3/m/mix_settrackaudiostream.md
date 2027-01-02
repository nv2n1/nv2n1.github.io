---
title: "MIX_SetTrackAudioStream(3)"
name: "mix_settrackaudiostream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrackaudiostream/"
description: "MIX_SetTrackAudioStream – Set a MIX_Track's input to an SDL_AudioStream."
---

<p>MIX_SetTrackAudioStream – Set a <b>MIX_Track</b>'s input to an SDL_AudioStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrackAudioStream(MIX_Track *track, SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>Using an audio stream allows the application to generate any type of audio, in any format, possibly procedurally or on-demand, and mix in with all other tracks.</p>
<p>When a track uses an audio stream, it will call SDL_GetAudioStreamData as it needs more audio to mix. The app can either buffer data to the stream ahead of time, or set a callback on the stream to provide data as needed. Please refer to SDL's documentation for details.</p>
<p>A given audio stream may only be assigned to a single track at a time; duplicate assignments won't return an error, but assigning a stream to multiple tracks will cause each track to read from the stream arbitrarily, causing confusion and incorrect mixing.</p>
<p>Once a track has a valid input, it can start mixing sound by calling <b>MIX_PlayTrack</b>(), or possibly <b>MIX_PlayTag</b>().</p>
<p>Calling this function with a NULL audio stream is legal, and removes any input from the track. If the track was currently playing, the next time the mixer runs, it'll notice this and mark the track as stopped, calling any assigned <b>MIX_TrackStoppedCallback</b>.</p>
<p>It is legal to change the input of a track while it's playing, however some states, like loop points, may cease to make sense with the new audio. In such a case, one can call <b>MIX_PlayTrack</b> again to adjust parameters.</p>
<p>The provided audio stream must remain valid until the track no longer needs it (either by changing the track's input or destroying the track).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track on which to set a new audio input.</dd> 
<dt><i>stream</i></dt> 
<dd>the audio stream to use as the track's input.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
