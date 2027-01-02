---
title: "MIX_MSToFrames(3)"
name: "mix_mstoframes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_mstoframes/"
description: "MIX_MSToFrames – Convert milliseconds to sample frames at a specific sample rate."
---

<p>MIX_MSToFrames – Convert milliseconds to sample frames at a specific sample rate.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
Sint64 MIX_MSToFrames(int sample_rate, Sint64 ms);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>sample_rate</b> is &lt;= 0, this returns -1. If <b>ms</b> is &lt; 0, this returns -1.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sample_rate</i></dt> 
<dd>the sample rate to use for conversion.</dd> 
<dt><i>ms</i></dt> 
<dd>the milliseconds to convert to rate-specific sample frames.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns Converted number of sample frames, or -1 for errors; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_FramesToMS</b>(3)</p>
