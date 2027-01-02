---
title: "MIX_SetTrackStoppedCallback(3)"
name: "mix_settrackstoppedcallback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrackstoppedcallback/"
description: "MIX_SetTrackStoppedCallback – Set a callback that fires when a MIX_Track is stopped."
---

<p>MIX_SetTrackStoppedCallback – Set a callback that fires when a <b>MIX_Track</b> is stopped.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrackStoppedCallback(MIX_Track *track, MIX_TrackStoppedCallback cb, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>When a track completes playback, either because it ran out of data to mix (and all loops were completed as well), or it was explicitly stopped by the app, it will fire the callback specified here.</p>
<p>Each track has its own unique callback.</p>
<p>Passing a NULL callback here is legal; it disables this track's callback.</p>
<p>Pausing a track will not fire the callback, nor will the callback fire on a playing track that is being destroyed.</p>
<p>It is legal to adjust the track, including changing its input and restarting it. If this is done because it ran out of data in the middle of mixing, the mixer will start mixing the new track state in its current run without any gap in the audio.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to assign this callback to.</dd> 
<dt><i>cb</i></dt> 
<dd>the function to call when the track stops. May be NULL.</dd> 
<dt><i>userdata</i></dt> 
<dd>an opaque pointer provided to the callback for its own personal use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_TrackStoppedCallback</b>(3type)</p>
