---
title: "MIX_TrackStoppedCallback(3)"
name: "mix_trackstoppedcallback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_trackstoppedcallback/"
description: "MIX_TrackStoppedCallback – A callback that fires when a MIX_Track is stopped."
---

<p>MIX_TrackStoppedCallback – A callback that fires when a <b>MIX_Track</b> is stopped.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
typedef void (SDLCALL *MIX_TrackStoppedCallback)(void *userdata, MIX_Track *track);</code></pre><h2>DESCRIPTION</h2>
<p>This callback is fired when a track completes playback, either because it ran out of data to mix (and all loops were completed as well), or it was explicitly stopped by the app. Pausing a track will not fire this callback.</p>
<p>It is legal to adjust the track, including changing its input and restarting it. If this is done because it ran out of data in the middle of mixing, the mixer will start mixing the new track state in its current run without any gap in the audio.</p>
<p>This callback will not fire when a playing track is destroyed.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an opaque pointer provided by the app for its personal use.</dd> 
<dt><i>track</i></dt> 
<dd>the track that has stopped.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_SetTrackStoppedCallback</b>(3)</p>
