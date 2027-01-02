---
title: "MIX_SetTrackCookedCallback(3)"
name: "mix_settrackcookedcallback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrackcookedcallback/"
description: "MIX_SetTrackCookedCallback – Set a callback that fires when the mixer has transformed a track's audio."
---

<p>MIX_SetTrackCookedCallback – Set a callback that fires when the mixer has transformed a track's audio.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrackCookedCallback(MIX_Track *track, MIX_TrackMixCallback cb, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>As a track needs to mix more data, it pulls from its input (a <b>MIX_Audio</b>, an SDL_AudioStream, etc). This input might be a compressed file format, like MP3, so a little more data is uncompressed from it.</p>
<p>Once the track has PCM data to start operating on, and its raw callback has completed, it will begin to transform the audio: gain, fading, frequency ratio, 3D positioning, etc.</p>
<p>A callback can be fired after all these transformations, but before the transformed data is mixed into other tracks. This lets an app view the data at the last moment that it is still a part of this track. It can also change the data in any way it pleases during this callback, and the mixer will continue as if this data came directly from the input.</p>
<p>Each track has its own unique cooked callback.</p>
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
<p><b>MIX_TrackMixCallback</b>(3type), <b>MIX_SetTrackRawCallback</b>(3)</p>
