---
title: "MIX_SetTrackLoops(3)"
name: "mix_settrackloops"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrackloops/"
description: "MIX_SetTrackLoops – Change the number of times a currently-playing track will loop."
---

<p>MIX_SetTrackLoops – Change the number of times a currently-playing track will loop.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrackLoops(MIX_Track *track, int num_loops);</code></pre><h2>DESCRIPTION</h2>
<p>This replaces any previously-set remaining loops. A value of 1 will loop to the start of playback one time. Zero will not loop at all. A value of -1 requests infinite loops. If the input is not seekable and <b>num_loops</b> isn't zero, this function will report success but the track will stop at the point it should loop.</p>
<p>The new loop count replaces any previous state, even if the track has already looped.</p>
<p>This has no effect on a track that is stopped, or rather, starting a stopped track later will set a new loop count, replacing this value. Stopped tracks can specify a loop count while starting via <b>MIX_PROP_PLAY_LOOPS_NUMBER</b>. This function is intended to alter that count in the middle of playback.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to configure.</dd> 
<dt><i>num_loops</i></dt> 
<dd>new number of times to loop. Zero to disable looping, -1 to loop infinitely.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GetTrackLoops</b>(3)</p>
