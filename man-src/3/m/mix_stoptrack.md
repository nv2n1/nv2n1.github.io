---
title: "MIX_StopTrack(3)"
name: "mix_stoptrack"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_stoptrack/"
description: "MIX_StopTrack – Halt a currently-playing track, possibly fading out over time."
---

<p>MIX_StopTrack – Halt a currently-playing track, possibly fading out over time.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_StopTrack(MIX_Track *track, Sint64 fade_out_frames);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>fade_out_frames</b> is &gt; 0, the track does not stop mixing immediately, but rather fades to silence over that many sample frames before stopping. Sample frames are specific to the input assigned to the track, to allow for sample-perfect mixing. <b>MIX_TrackMSToFrames</b>() can be used to convert milliseconds to an appropriate value here.</p>
<p>If the track ends normally while the fade-out is still in progress, the audio stops there; the fade is not adjusted to be shorter if it will last longer than the audio remaining.</p>
<p>Once a track has completed any fadeout and come to a stop, it will call its <b>MIX_TrackStoppedCallback</b>, if any. It is legal to assign the track a new input and/or restart it during this callback.</p>
<p>It is legal to halt a track that's already stopped. It does nothing, and returns true.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to halt.</dd> 
<dt><i>fade_out_frames</i></dt> 
<dd>the number of sample frames to spend fading out to silence before halting. 0 to stop immediately.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the track has stopped, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_PlayTrack</b>(3)</p>
