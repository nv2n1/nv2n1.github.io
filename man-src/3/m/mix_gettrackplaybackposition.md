---
title: "MIX_GetTrackPlaybackPosition(3)"
name: "mix_gettrackplaybackposition"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_gettrackplaybackposition/"
description: "MIX_GetTrackPlaybackPosition – Get the current input position of a playing track."
---

<p>MIX_GetTrackPlaybackPosition – Get the current input position of a playing track.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
Sint64 MIX_GetTrackPlaybackPosition(MIX_Track *track);</code></pre><h2>DESCRIPTION</h2>
<p>(Not to be confused with <b>MIX_GetTrack3DPosition</b>(), which is positioning of the track in 3D space, not the playback position of its audio data.)</p>
<p>Position is defined in _sample frames_ of decoded audio, not units of time, so that sample-perfect mixing can be achieved. To instead operate in units of time, use <b>MIX_TrackFramesToMS</b>() to convert the return value to milliseconds.</p>
<p>Stopped and paused tracks will report the position when they halted. Playing tracks will report the current position, which will change over time.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to change.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the track's current sample frame position, or -1 on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_SetTrackPlaybackPosition</b>(3)</p>
