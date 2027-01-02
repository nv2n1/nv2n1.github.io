---
title: "MIX_TrackFramesToMS(3)"
name: "mix_trackframestoms"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_trackframestoms/"
description: "MIX_TrackFramesToMS – Convert sample frames for a track's current format to milliseconds."
---

<p>MIX_TrackFramesToMS – Convert sample frames for a track's current format to milliseconds.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
Sint64 MIX_TrackFramesToMS(MIX_Track *track, Sint64 frames);</code></pre><h2>DESCRIPTION</h2>
<p>This calculates time based on the track's current input format, which can change when its input does, and also if that input changes formats mid-stream (for example, if decoding a file that is two MP3s concatenated together).</p>
<p>Sample frames are more precise than milliseconds, so out of necessity, this function will approximate by rounding down to the closest full millisecond.</p>
<p>On various errors <b></b>(<b>MIX_Init</b>() was not called, the track is NULL), this returns -1. If the track has no input, this returns -1. If <b>frames</b> is &lt; 0, this returns -1.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to query.</dd> 
<dt><i>frames</i></dt> 
<dd>the track-specific sample frames to convert to milliseconds.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns Converted number of milliseconds, or -1 for errors/no input; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_TrackMSToFrames</b>(3)</p>
