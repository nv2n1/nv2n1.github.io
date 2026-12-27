---
title: "SDL_GetAudioDeviceName(3)"
name: "sdl_getaudiodevicename"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudiodevicename/"
description: "SDL_GetAudioDeviceName – Get the human-readable name of a specific audio device."
---

<p>SDL_GetAudioDeviceName – Get the human-readable name of a specific audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
const char * SDL_GetAudioDeviceName(SDL_AudioDeviceID devid);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: this function will work with <b>SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK</b> and <b>SDL_AUDIO_DEVICE_DEFAULT_RECORDING</b>, returning the current default physical devices' names. However, as the default device may change at any time, it is likely better to show a generic name to the user, like &quot;System default audio device&quot; or perhaps &quot;default [currently %s]&quot;. Do not store this name to disk to reidentify the device in a later run of the program, as the default might change in general, and the string will be the name of a specific device and not the abstract system default.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>the instance ID of the device to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the audio device, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAudioPlaybackDevices</b>(3), <b>SDL_GetAudioRecordingDevices</b>(3)</p>
