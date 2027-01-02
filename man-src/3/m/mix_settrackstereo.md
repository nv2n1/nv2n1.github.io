---
title: "MIX_SetTrackStereo(3)"
name: "mix_settrackstereo"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrackstereo/"
description: "MIX_SetTrackStereo – Force a track to stereo output, with optionally left/right panning."
---

<p>MIX_SetTrackStereo – Force a track to stereo output, with optionally left/right panning.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrackStereo(MIX_Track *track, const MIX_StereoGains *gains);</code></pre><h2>DESCRIPTION</h2>
<p>This will cause the output of the track to convert to stereo, and then mix it only onto the Front Left and Front Right speakers, regardless of the speaker configuration. The left and right channels are modulated by <b>gains</b>, which can be used to produce panning effects. This function may be called to adjust the gains at any time.</p>
<p>If <b>gains</b> is not NULL, this track will be switched into forced-stereo mode. If <b>gains</b> is NULL, this will disable spatialization (both the forced-stereo mode of this function and full 3D spatialization of <b>MIX_SetTrack3DPosition</b>()).</p>
<p>Negative gains are clamped to zero; there is no clamp for maximum, so one could set the value &gt; 1.0f to make a channel louder.</p>
<p>The track's 3D position, reported by <b>MIX_GetTrack3DPosition</b>(), will be reset to (0, 0, 0).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to adjust.</dd> 
<dt><i>gains</i></dt> 
<dd>the per-channel gains, or NULL to disable spatialization.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_SetTrack3DPosition</b>(3)</p>
