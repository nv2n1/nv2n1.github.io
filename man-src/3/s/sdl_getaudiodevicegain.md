---
title: "SDL_GetAudioDeviceGain(3)"
name: "sdl_getaudiodevicegain"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudiodevicegain/"
description: "SDL_GetAudioDeviceGain – Get the gain of an audio device."
---

<p>SDL_GetAudioDeviceGain – Get the gain of an audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
float SDL_GetAudioDeviceGain(SDL_AudioDeviceID devid);</code></pre><h2>DESCRIPTION</h2>
<p>The gain of a device is its volume; a larger gain means a louder output, with a gain of zero being silence.</p>
<p>Audio devices default to a gain of 1.0f (no change in output).</p>
<p>Physical devices may not have their gain changed, only logical devices, and this function will always return -1.0f when used on physical devices.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>the audio device to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the gain of the device or -1.0f on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAudioDeviceGain</b>(3)</p>
