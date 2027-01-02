---
title: "MIX_GetTrackGain(3)"
name: "mix_gettrackgain"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_gettrackgain/"
description: "MIX_GetTrackGain – Get a track's gain control."
---

<p>MIX_GetTrackGain – Get a track's gain control.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
float MIX_GetTrackGain(MIX_Track *track);</code></pre><h2>DESCRIPTION</h2>
<p>This returns the last value set through <b>MIX_SetTrackGain</b>(), or 1.0f if no value has ever been explicitly set.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the track's current gain.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_SetTrackGain</b>(3), <b>MIX_GetMixerGain</b>(3)</p>
