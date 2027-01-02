---
title: "MIX_TrackMixCallback(3)"
name: "mix_trackmixcallback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_trackmixcallback/"
description: "MIX_TrackMixCallback – A callback that fires when a MIX_Track is mixing at various stages."
---

<p>MIX_TrackMixCallback – A callback that fires when a <b>MIX_Track</b> is mixing at various stages.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
typedef void (SDLCALL *MIX_TrackMixCallback)(void *userdata, MIX_Track *track, const SDL_AudioSpec *spec, float *pcm, int samples);</code></pre><h2>DESCRIPTION</h2>
<p>This callback is fired for different parts of the mixing pipeline, and gives the app visbility into the audio data that is being generated at various stages.</p>
<p>The audio data passed through here is _not_ const data; the app is permitted to change it in any way it likes, and those changes will propagate through the mixing pipeline.</p>
<p>An audiospec is provided. Different tracks might be in different formats, and an app needs to be able to handle that, but SDL_mixer always does its mixing work in 32-bit float samples, even if the inputs or final output are not floating point. As such, <b>spec-&gt;format</b> will always be <b>SDL_AUDIO_F32</b> and <b>pcm</b> hardcoded to be a float pointer.</p>
<p><b>samples</b> is the number of float values pointed to by <b>pcm</b>: samples, not sample frames! There are no promises how many samples will be provided per-callback, and this number can vary wildly from call to call, depending on many factors.</p>
<p>Making changes to the track during this callback is undefined behavior. Change the data in <b>pcm</b> but not the track itself.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an opaque pointer provided by the app for its personal use.</dd> 
<dt><i>track</i></dt> 
<dd>the track that is being mixed.</dd> 
<dt><i>spec</i></dt> 
<dd>the format of the data in <b>pcm</b>.  </dd> 
<dt><i>pcm</i></dt> 
<dd>the raw PCM data in float32 format.</dd> 
<dt><i>samples</i></dt> 
<dd>the number of float values pointed to by <b>pcm</b>.  </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_SetTrackRawCallback</b>(3), <b>MIX_SetTrackCookedCallback</b>(3)</p>
