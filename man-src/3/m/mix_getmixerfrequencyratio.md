---
title: "MIX_GetMixerFrequencyRatio(3)"
name: "mix_getmixerfrequencyratio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_getmixerfrequencyratio/"
description: "MIX_GetMixerFrequencyRatio – Get a mixer's master frequency ratio."
---

<p>MIX_GetMixerFrequencyRatio – Get a mixer's master frequency ratio.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
float MIX_GetMixerFrequencyRatio(MIX_Mixer *mixer);</code></pre><h2>DESCRIPTION</h2>
<p>This returns the last value set through <b>MIX_SetMixerFrequencyRatio</b>(), or 1.0f if no value has ever been explicitly set.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the mixer's current master frequency ratio.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_SetMixerFrequencyRatio</b>(3), <b>MIX_GetTrackFrequencyRatio</b>(3)</p>
