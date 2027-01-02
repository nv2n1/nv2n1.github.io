---
title: "MIX_ResumeTrack(3)"
name: "mix_resumetrack"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_resumetrack/"
description: "MIX_ResumeTrack – Resume a currently-paused track."
---

<p>MIX_ResumeTrack – Resume a currently-paused track.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_ResumeTrack(MIX_Track *track);</code></pre><h2>DESCRIPTION</h2>
<p>A paused track is not considered &quot;stopped,&quot; so its <b>MIX_TrackStoppedCallback</b> will not fire if paused, but it won't change state by default, generate audio, or generally make progress, until it is resumed.</p>
<p>It is legal to resume a track that's in any state (playing, paused, or stopped). Unless the track is currently paused, resuming does nothing, and returns true. A false return is only used to signal errors here (such as <b>MIX_Init</b> not being called or <b>track</b> being NULL).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to resume.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the track has resumed, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_PauseTrack</b>(3)</p>
