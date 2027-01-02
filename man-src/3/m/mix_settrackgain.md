---
title: "MIX_SetTrackGain(3)"
name: "mix_settrackgain"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrackgain/"
description: "MIX_SetTrackGain – Set a track's gain control."
---

<p>MIX_SetTrackGain – Set a track's gain control.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrackGain(MIX_Track *track, float gain);</code></pre><h2>DESCRIPTION</h2>
<p>Each track has its own gain, to adjust its overall volume. Each sample from this track is modulated by this gain value. A gain of zero will generate silence, 1.0f will not change the mixed volume, and larger than 1.0f will increase the volume. Negative values are illegal. There is no maximum gain specified, but this can quickly get extremely loud, so please be careful with this setting.</p>
<p>A track's gain defaults to 1.0f.</p>
<p>This value can be changed at any time to adjust the future mix.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to adjust.</dd> 
<dt><i>gain</i></dt> 
<dd>the new gain value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GetTrackGain</b>(3), <b>MIX_SetMixerGain</b>(3)</p>
