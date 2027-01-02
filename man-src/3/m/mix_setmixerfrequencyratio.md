---
title: "MIX_SetMixerFrequencyRatio(3)"
name: "mix_setmixerfrequencyratio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_setmixerfrequencyratio/"
description: "MIX_SetMixerFrequencyRatio – Set a mixer's master frequency ratio."
---

<p>MIX_SetMixerFrequencyRatio – Set a mixer's master frequency ratio.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetMixerFrequencyRatio(MIX_Mixer *mixer, float ratio);</code></pre><h2>DESCRIPTION</h2>
<p>Each mixer has a master frequency ratio, that affects the entire mix. This can cause the final output to change speed and pitch. A value greater than 1.0f will play the audio faster, and at a higher pitch. A value less than 1.0f will play the audio slower, and at a lower pitch. 1.0f is normal speed.</p>
<p>Each track _also_ has a frequency ratio; it will be applied when mixing that track's audio regardless of the master setting. The master setting affects the final output after all mixing has been completed.</p>
<p>A mixer's master frequency ratio defaults to 1.0f.</p>
<p>This value can be changed at any time to adjust the future mix.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer to adjust.</dd> 
<dt><i>ratio</i></dt> 
<dd>the frequency ratio. Must be between 0.01f and 100.0f.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GetMixerFrequencyRatio</b>(3), <b>MIX_SetTrackFrequencyRatio</b>(3)</p>
