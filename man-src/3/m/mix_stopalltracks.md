---
title: "MIX_StopAllTracks(3)"
name: "mix_stopalltracks"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_stopalltracks/"
description: "MIX_StopAllTracks – Halt all currently-playing tracks, possibly fading out over time."
---

<p>MIX_StopAllTracks – Halt all currently-playing tracks, possibly fading out over time.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_StopAllTracks(MIX_Mixer *mixer, Sint64 fade_out_ms);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>fade_out_ms</b> is &gt; 0, the tracks do not stop mixing immediately, but rather fades to silence over that many milliseconds before stopping. Note that this is different than <b>MIX_StopTrack</b>(), which wants sample frames; this function takes milliseconds because different tracks might have different sample rates.</p>
<p>If a track ends normally while the fade-out is still in progress, the audio stops there; the fade is not adjusted to be shorter if it will last longer than the audio remaining.</p>
<p>Once a track has completed any fadeout and come to a stop, it will call its <b>MIX_TrackStoppedCallback</b>, if any. It is legal to assign the track a new input and/or restart it during this callback.</p>
<p>This function does not prevent new play requests from being made; it’s legal to use this function to begin fading all playing tracks but then start other tracks playing normally while those fade-outs are still in progress.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer on which to stop all tracks.</dd> 
<dt><i>fade_out_ms</i></dt> 
<dd>the number of milliseconds to spend fading out to silence before halting. 0 to stop immediately.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_StopTrack</b>(3)</p>
