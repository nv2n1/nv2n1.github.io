---
title: "MIX_SetTrackPlaybackPosition(3)"
name: "mix_settrackplaybackposition"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrackplaybackposition/"
description: "MIX_SetTrackPlaybackPosition – Seek a playing track to a new position in its input."
---

<p>MIX_SetTrackPlaybackPosition – Seek a playing track to a new position in its input.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrackPlaybackPosition(MIX_Track *track, Sint64 frames);</code></pre><h2>DESCRIPTION</h2>
<p>(Not to be confused with <b>MIX_SetTrack3DPosition</b>(), which is positioning of the track in 3D space, not the playback position of its audio data.)</p>
<p>On a playing track, the next time the mixer runs, it will start mixing from the new position.</p>
<p>Position is defined in _sample frames_ of decoded audio, not units of time, so that sample-perfect mixing can be achieved. To instead operate in units of time, use <b>MIX_TrackMSToFrames</b>() to get the approximate sample frames for a given tick.</p>
<p>This function requires an input that can seek (so it can not be used if the input was set with <b>MIX_SetTrackAudioStream</b>()), and a audio file format that allows seeking. SDL_mixer's decoders for some file formats do not offer seeking, or can only seek to times, not exact sample frames, in which case the final position may be off by some amount of sample frames. Please check your audio data and file bug reports if appropriate.</p>
<p>It's legal to call this function on a track that is stopped, but a future call to <b>MIX_PlayTrack</b>() will reset the start position anyhow. Paused tracks will resume at the new input position.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to change.</dd> 
<dt><i>frames</i></dt> 
<dd>the sample frame position to seek to.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GetTrackPlaybackPosition</b>(3)</p>
