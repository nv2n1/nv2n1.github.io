---
title: "SDL_GetAudioDeviceChannelMap(3)"
name: "sdl_getaudiodevicechannelmap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudiodevicechannelmap/"
description: "SDL_GetAudioDeviceChannelMap – Get the current channel map of an audio device."
---

<p>SDL_GetAudioDeviceChannelMap – Get the current channel map of an audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
int * SDL_GetAudioDeviceChannelMap(SDL_AudioDeviceID devid, int *count);</code></pre><h2>DESCRIPTION</h2>
<p>Channel maps are optional; most things do not need them, instead passing data in the [order that SDL expects](CategoryAudio#channel-layouts).</p>
<p>Audio devices usually have no remapping applied. This is represented by returning NULL, and does not signify an error.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>the instance ID of the device to query.</dd> 
<dt><i>count</i></dt> 
<dd>On output, set to number of channels in the map. Can be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an array of the current channel mapping, with as many elements as the current output spec's channels, or NULL if default. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAudioStreamInputChannelMap</b>(3)</p>
