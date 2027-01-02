---
title: "MIX_StereoGains(3)"
name: "mix_stereogains"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_stereogains/"
description: "MIX_StereoGains – A set of per-channel gains for tracks using MIX_SetTrackStereo()."
---

<p>MIX_StereoGains – A set of per-channel gains for tracks using <b>MIX_SetTrackStereo</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
typedef struct MIX_StereoGains
{
    float left;   /**&lt; left channel gain */
    float right;  /**&lt; right channel gain */
} MIX_StereoGains;</code></pre><h2>DESCRIPTION</h2>
<p>When forcing a track to stereo, the app can specify a per-channel gain, to further adjust the left or right outputs.</p>
<p>When mixing audio that has been forced to stereo, each channel is modulated by these values. A value of 1.0f produces no change, 0.0f produces silence.</p>
<p>A simple panning effect would be to set <b>left</b> to the desired value and <b>right</b> to <b>1.0f - left</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_SetTrackStereo</b>(3)</p>
