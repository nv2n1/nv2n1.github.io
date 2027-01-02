---
title: "MIX_GetTrackFadeFrames(3)"
name: "mix_gettrackfadeframes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_gettrackfadeframes/"
description: "MIX_GetTrackFadeFrames – Query whether a given track is fading."
---

<p>MIX_GetTrackFadeFrames – Query whether a given track is fading.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
Sint64 MIX_GetTrackFadeFrames(MIX_Track *track);</code></pre><h2>DESCRIPTION</h2>
<p>This specifically checks if the track is _not stopped_ (paused or playing), and it is fading in or out, and returns the number of frames remaining in the fade.</p>
<p>If fading out, the returned value will be negative. When fading in, the returned value will be positive. If not fading, this function returns zero.</p>
<p>On various errors <b></b>(<b>MIX_Init</b>() was not called, the track is NULL), this returns 0, but there is no mechanism to distinguish errors from tracks that aren't fading.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns less than 0 if the track is fading out, greater than 0 if fading in, zero otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
