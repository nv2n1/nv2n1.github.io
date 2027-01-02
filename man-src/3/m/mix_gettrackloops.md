---
title: "MIX_GetTrackLoops(3)"
name: "mix_gettrackloops"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_gettrackloops/"
description: "MIX_GetTrackLoops – Query how many loops remain for a given track."
---

<p>MIX_GetTrackLoops – Query how many loops remain for a given track.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
int MIX_GetTrackLoops(MIX_Track *track);</code></pre><h2>DESCRIPTION</h2>
<p>This returns the number of loops still pending; if a track will eventually complete and loop to play again one more time, this will return 1. If a track _was_ looping but is on its final iteration of the loop (will stop when this iteration completes), this will return zero.</p>
<p>A track that is looping infinitely will return -1. This value does not report an error in this case.</p>
<p>A track that is stopped (not playing and not paused) will have zero loops remaining.</p>
<p>On various errors <b></b>(<b>MIX_Init</b>() was not called, the track is NULL), this returns zero, but there is no mechanism to distinguish errors from non-looping tracks.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of pending loops, zero if not looping, and -1 if looping infinitely.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
