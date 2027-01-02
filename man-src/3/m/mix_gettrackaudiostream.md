---
title: "MIX_GetTrackAudioStream(3)"
name: "mix_gettrackaudiostream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_gettrackaudiostream/"
description: "MIX_GetTrackAudioStream – Query the SDL_AudioStream assigned to a track."
---

<p>MIX_GetTrackAudioStream – Query the SDL_AudioStream assigned to a track.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
SDL_AudioStream * MIX_GetTrackAudioStream(MIX_Track *track);</code></pre><h2>DESCRIPTION</h2>
<p>This returns the SDL_AudioStream object currently assigned to <b>track</b> through a call to <b>MIX_SetTrackAudioStream</b>(). If there is none assigned, or the track has an input that isn't an SDL_AudioStream (such as a <b>MIX_Audio</b> or SDL_IOStream), this will return NULL.</p>
<p>On various errors <b></b>(<b>MIX_Init</b>() was not called, the track is NULL), this returns NULL, but there is no mechanism to distinguish errors from tracks without a valid input.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an SDL_AudioStream if available, NULL if not.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GetTrackAudio</b>(3)</p>
