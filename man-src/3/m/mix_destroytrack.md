---
title: "MIX_DestroyTrack(3)"
name: "mix_destroytrack"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_destroytrack/"
description: "MIX_DestroyTrack – Destroy the specified track."
---

<p>MIX_DestroyTrack – Destroy the specified track.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
void MIX_DestroyTrack(MIX_Track *track);</code></pre><h2>DESCRIPTION</h2>
<p>If the track is currently playing, it will be stopped immediately, without any fadeout. If there is a callback set through <b>MIX_SetTrackStoppedCallback</b>(), it will _not_ be called.</p>
<p>If the mixer is currently mixing in another thread, this will block until it finishes. Destroying a track from the mixer thread itself (during a callback) will cause it to be destroyed as soon as this iteration of the mixer thread is not using it; in this scenario, destroying a track and then making futher changes to it is considered undefined behavior.</p>
<p>Destroying a NULL <b>MIX_Track</b> is a legal no-op.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
