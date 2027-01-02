---
title: "MIX_FramesToMS(3)"
name: "mix_framestoms"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_framestoms/"
description: "MIX_FramesToMS – Convert sample frames, at a specific sample rate, to milliseconds."
---

<p>MIX_FramesToMS – Convert sample frames, at a specific sample rate, to milliseconds.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
Sint64 MIX_FramesToMS(int sample_rate, Sint64 frames);</code></pre><h2>DESCRIPTION</h2>
<p>Sample frames are more precise than milliseconds, so out of necessity, this function will approximate by rounding down to the closest full millisecond.</p>
<p>If <b>sample_rate</b> is &lt;= 0, this returns -1. If <b>frames</b> is &lt; 0, this returns -1.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sample_rate</i></dt> 
<dd>the sample rate to use for conversion.</dd> 
<dt><i>frames</i></dt> 
<dd>the rate-specific sample frames to convert to milliseconds.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns Converted number of milliseconds, or -1 for errors; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_MSToFrames</b>(3)</p>
