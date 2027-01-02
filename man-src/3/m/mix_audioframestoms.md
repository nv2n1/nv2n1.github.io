---
title: "MIX_AudioFramesToMS(3)"
name: "mix_audioframestoms"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_audioframestoms/"
description: "MIX_AudioFramesToMS – Convert sample frames for a MIX_Audio's format to milliseconds."
---

<p>MIX_AudioFramesToMS – Convert sample frames for a <b>MIX_Audio</b>'s format to milliseconds.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
Sint64 MIX_AudioFramesToMS(MIX_Audio *audio, Sint64 frames);</code></pre><h2>DESCRIPTION</h2>
<p>This calculates time based on the audio's initial format, even if the format would change mid-stream.</p>
<p>Sample frames are more precise than milliseconds, so out of necessity, this function will approximate by rounding down to the closest full millisecond.</p>
<p>If <b>frames</b> is &lt; 0, this returns -1.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>audio</i></dt> 
<dd>the audio to query.</dd> 
<dt><i>frames</i></dt> 
<dd>the audio-specific sample frames to convert to milliseconds.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns Converted number of milliseconds, or -1 for errors/no input; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_AudioMSToFrames</b>(3)</p>
