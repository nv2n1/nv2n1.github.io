---
title: "MIX_ResumeAllTracks(3)"
name: "mix_resumealltracks"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_resumealltracks/"
description: "MIX_ResumeAllTracks – Resume all currently-paused tracks."
---

<p>MIX_ResumeAllTracks – Resume all currently-paused tracks.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_ResumeAllTracks(MIX_Mixer *mixer);</code></pre><h2>DESCRIPTION</h2>
<p>A paused track is not considered &quot;stopped,&quot; so its <b>MIX_TrackStoppedCallback</b> will not fire if paused, but it won't change state by default, generate audio, or generally make progress, until it is resumed.</p>
<p>This function makes all tracks on the specified mixer that are currently paused move to a playing state.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer on which to resume all tracks.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_PauseTrack</b>(3), <b>MIX_PauseAllTracks</b>(3)</p>
