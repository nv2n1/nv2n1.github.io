---
title: "MIX_SetTagGain(3)"
name: "mix_settaggain"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settaggain/"
description: "MIX_SetTagGain – Set the gain control of all tracks with a specific tag."
---

<p>MIX_SetTagGain – Set the gain control of all tracks with a specific tag.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTagGain(MIX_Mixer *mixer, const char *tag, float gain);</code></pre><h2>DESCRIPTION</h2>
<p>Each track has its own gain, to adjust its overall volume. Each sample from this track is modulated by this gain value. A gain of zero will generate silence, 1.0f will not change the mixed volume, and larger than 1.0f will increase the volume. Negative values are illegal. There is no maximum gain specified, but this can quickly get extremely loud, so please be careful with this setting.</p>
<p>A track's gain defaults to 1.0f.</p>
<p>This will change the gain control on tracks on the specified mixer that have the specified tag.</p>
<p>From the point of view of the mixing process, all tracks that successfully change gain values will do so at the exact same moment.</p>
<p>This value can be changed at any time to adjust the future mix.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer on which to look for tagged tracks.</dd> 
<dt><i>tag</i></dt> 
<dd>the tag to use when searching for tracks.</dd> 
<dt><i>gain</i></dt> 
<dd>the new gain value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GetTrackGain</b>(3), <b>MIX_SetTrackGain</b>(3), <b>MIX_SetMixerGain</b>(3), <b>MIX_TagTrack</b>(3)</p>
