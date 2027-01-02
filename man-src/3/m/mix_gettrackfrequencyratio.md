---
title: "MIX_GetTrackFrequencyRatio(3)"
name: "mix_gettrackfrequencyratio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_gettrackfrequencyratio/"
description: "MIX_GetTrackFrequencyRatio – Query the frequency ratio of a track."
---

<p>MIX_GetTrackFrequencyRatio – Query the frequency ratio of a track.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
float MIX_GetTrackFrequencyRatio(MIX_Track *track);</code></pre><h2>DESCRIPTION</h2>
<p>The frequency ratio is used to adjust the rate at which audio data is consumed. Changing this effectively modifies the speed and pitch of the track's audio. A value greater than 1.0f will play the audio faster, and at a higher pitch. A value less than 1.0f will play the audio slower, and at a lower pitch. 1.0f is normal speed.</p>
<p>The default value is 1.0f.</p>
<p>On various errors <b></b>(<b>MIX_Init</b>() was not called, the track is NULL), this returns 0.0f. Since this is not a valid value to set, this can be seen as an error state.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track on which to query the frequency ratio.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current frequency ratio, or 0.0f on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GetTrackFrequencyRatio</b>(3)</p>
