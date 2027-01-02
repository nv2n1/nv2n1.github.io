---
title: "MIX_SetMixerGain(3)"
name: "mix_setmixergain"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_setmixergain/"
description: "MIX_SetMixerGain – Set a mixer's master gain control."
---

<p>MIX_SetMixerGain – Set a mixer's master gain control.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetMixerGain(MIX_Mixer *mixer, float gain);</code></pre><h2>DESCRIPTION</h2>
<p>Each mixer has a master gain, to adjust the volume of the entire mix. Each sample passing through the pipeline is modulated by this gain value. A gain of zero will generate silence, 1.0f will not change the mixed volume, and larger than 1.0f will increase the volume. Negative values are illegal. There is no maximum gain specified, but this can quickly get extremely loud, so please be careful with this setting.</p>
<p>A mixer's master gain defaults to 1.0f.</p>
<p>This value can be changed at any time to adjust the future mix.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer to adjust.</dd> 
<dt><i>gain</i></dt> 
<dd>the new gain value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GetMixerGain</b>(3), <b>MIX_SetTrackGain</b>(3)</p>
