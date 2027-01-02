---
title: "MIX_TrackPlaying(3)"
name: "mix_trackplaying"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_trackplaying/"
description: "MIX_TrackPlaying – Query if a track is currently playing."
---

<p>MIX_TrackPlaying – Query if a track is currently playing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_TrackPlaying(MIX_Track *track);</code></pre><h2>DESCRIPTION</h2>
<p>If this returns true, the track is currently contributing to the mixer's output (it's &quot;playing&quot;). It is not stopped nor paused.</p>
<p>On various errors <b></b>(<b>MIX_Init</b>() was not called, the track is NULL), this returns false, but there is no mechanism to distinguish errors from non-playing tracks.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if playing, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_PlayTrack</b>(3), <b>MIX_PauseTrack</b>(3), <b>MIX_ResumeTrack</b>(3), <b>MIX_StopTrack</b>(3), <b>MIX_TrackPaused</b>(3)</p>
