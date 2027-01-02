---
title: "MIX_SetTrackRawCallback(3)"
name: "mix_settrackrawcallback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrackrawcallback/"
description: "MIX_SetTrackRawCallback – Set a callback that fires when a MIX_Track has initial decoded audio."
---

<p>MIX_SetTrackRawCallback – Set a callback that fires when a <b>MIX_Track</b> has initial decoded audio.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrackRawCallback(MIX_Track *track, MIX_TrackMixCallback cb, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>As a track needs to mix more data, it pulls from its input (a <b>MIX_Audio</b>, an SDL_AudioStream, etc). This input might be a compressed file format, like MP3, so a little more data is uncompressed from it.</p>
<p>Once the track has PCM data to start operating on, it can fire a callback before _any_ changes to the raw PCM input have happened. This lets an app view the data before it has gone through transformations such as gain, 3D positioning, fading, etc. It can also change the data in any way it pleases during this callback, and the mixer will continue as if this data came directly from the input.</p>
<p>Each track has its own unique raw callback.</p>
<p>Passing a NULL callback here is legal; it disables this track's callback.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to assign this callback to.</dd> 
<dt><i>cb</i></dt> 
<dd>the function to call when the track mixes. May be NULL.</dd> 
<dt><i>userdata</i></dt> 
<dd>an opaque pointer provided to the callback for its own personal use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_TrackMixCallback</b>(3type), <b>MIX_SetTrackCookedCallback</b>(3)</p>
