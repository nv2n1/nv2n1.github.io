---
title: "MIX_GetTrackRemaining(3)"
name: "mix_gettrackremaining"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_gettrackremaining/"
description: "MIX_GetTrackRemaining – Return the number of sample frames remaining to be mixed in a track."
---

<p>MIX_GetTrackRemaining – Return the number of sample frames remaining to be mixed in a track.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
Sint64 MIX_GetTrackRemaining(MIX_Track *track);</code></pre><h2>DESCRIPTION</h2>
<p>If the track is playing or paused, and its total duration is known, this will report how much audio is left to mix. If the track is playing, future calls to this function will report different values.</p>
<p>Remaining audio is defined in _sample frames_ of decoded audio, not units of time, so that sample-perfect mixing can be achieved. To instead operate in units of time, use <b>MIX_TrackFramesToMS</b>() to convert the return value to milliseconds.</p>
<p>This function does not take into account fade-outs or looping, just the current mixing position vs the duration of the track.</p>
<p>If the duration of the track isn't known, or <b>track</b> is NULL, this function returns -1. A stopped track reports 0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the total sample frames still to be mixed, or -1 if unknown.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
