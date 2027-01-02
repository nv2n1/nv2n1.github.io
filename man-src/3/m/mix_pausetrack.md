---
title: "MIX_PauseTrack(3)"
name: "mix_pausetrack"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_pausetrack/"
description: "MIX_PauseTrack – Pause a currently-playing track."
---

<p>MIX_PauseTrack – Pause a currently-playing track.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_PauseTrack(MIX_Track *track);</code></pre><h2>DESCRIPTION</h2>
<p>A paused track is not considered &quot;stopped,&quot; so its <b>MIX_TrackStoppedCallback</b> will not fire if paused, but it won't change state by default, generate audio, or generally make progress, until it is resumed.</p>
<p>It is legal to pause a track that's in any state (playing, already paused, or stopped). Unless the track is currently playing, pausing does nothing, and returns true. A false return is only used to signal errors here (such as <b>MIX_Init</b> not being called or <b>track</b> being NULL).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to pause.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the track has paused, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_ResumeTrack</b>(3)</p>
