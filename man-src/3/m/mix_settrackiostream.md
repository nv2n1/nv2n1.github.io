---
title: "MIX_SetTrackIOStream(3)"
name: "mix_settrackiostream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrackiostream/"
description: "MIX_SetTrackIOStream – Set a MIX_Track's input to an SDL_IOStream."
---

<p>MIX_SetTrackIOStream – Set a <b>MIX_Track</b>'s input to an SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrackIOStream(MIX_Track *track, SDL_IOStream *io, bool closeio);</code></pre><h2>DESCRIPTION</h2>
<p>This is not the recommended way to set a track's input, but this can be useful for a very specific scenario: a large file, to be played once, that must be read from disk in small chunks as needed. In most cases, however, it is preferable to create a <b>MIX_Audio</b> ahead of time and use <b>MIX_SetTrackAudio</b>() instead.</p>
<p>The stream supplied here should provide an audio file in a supported format. SDL_mixer will parse it during this call to make sure it's valid, and then will read file data from the stream as it needs to decode more during mixing.</p>
<p>The stream must be able to seek through the complete set of data, or this function will fail.</p>
<p>A given IOStream may only be assigned to a single track at a time; duplicate assignments won't return an error, but assigning a stream to multiple tracks will cause each track to read from the stream arbitrarily, causing confusion, incorrect mixing, or failure to decode.</p>
<p>Once a track has a valid input, it can start mixing sound by calling <b>MIX_PlayTrack</b>(), or possibly <b>MIX_PlayTag</b>().</p>
<p>Calling this function with a NULL stream is legal, and removes any input from the track. If the track was currently playing, the next time the mixer runs, it'll notice this and mark the track as stopped, calling any assigned <b>MIX_TrackStoppedCallback</b>.</p>
<p>It is legal to change the input of a track while it's playing, however some states, like loop points, may cease to make sense with the new audio. In such a case, one can call <b>MIX_PlayTrack</b> again to adjust parameters.</p>
<p>The provided stream must remain valid until the track no longer needs it (either by changing the track's input or destroying the track).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track on which to set a new audio input.</dd> 
<dt><i>io</i></dt> 
<dd>the new i/o stream to use as the track's input.</dd> 
<dt><i>closeio</i></dt> 
<dd>if true, close the stream when done with it.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_SetTrackRawIOStream</b>(3)</p>
