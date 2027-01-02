---
title: "MIX_TrackMSToFrames(3)"
name: "mix_trackmstoframes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_trackmstoframes/"
description: "MIX_TrackMSToFrames – Convert milliseconds to sample frames for a track's current format."
---

<p>MIX_TrackMSToFrames – Convert milliseconds to sample frames for a track's current format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
Sint64 MIX_TrackMSToFrames(MIX_Track *track, Sint64 ms);</code></pre><h2>DESCRIPTION</h2>
<p>This calculates time based on the track's current input format, which can change when its input does, and also if that input changes formats mid-stream (for example, if decoding a file that is two MP3s concatenated together).</p>
<p>On various errors <b></b>(<b>MIX_Init</b>() was not called, the track is NULL), this returns -1. If the track has no input, this returns -1. If <b>ms</b> is &lt; 0, this returns -1.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to query.</dd> 
<dt><i>ms</i></dt> 
<dd>the milliseconds to convert to track-specific sample frames.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns Converted number of sample frames, or -1 for errors/no input; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_TrackFramesToMS</b>(3)</p>
