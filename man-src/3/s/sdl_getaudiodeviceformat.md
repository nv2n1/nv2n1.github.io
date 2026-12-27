---
title: "SDL_GetAudioDeviceFormat(3)"
name: "sdl_getaudiodeviceformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudiodeviceformat/"
description: "SDL_GetAudioDeviceFormat – Get the current audio format of a specific audio device."
---

<p>SDL_GetAudioDeviceFormat – Get the current audio format of a specific audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_GetAudioDeviceFormat(SDL_AudioDeviceID devid, SDL_AudioSpec *spec, int *sample_frames);</code></pre><h2>DESCRIPTION</h2>
<p>For an opened device, this will report the format the device is currently using. If the device isn't yet opened, this will report the device's preferred format (or a reasonable default if this can't be determined).</p>
<p>You may also specify <b>SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK</b> or <b>SDL_AUDIO_DEVICE_DEFAULT_RECORDING</b> here, which is useful for getting a reasonable recommendation before opening the system-recommended default device.</p>
<p>You can also use this to request the current device buffer size. This is specified in sample frames and represents the amount of data SDL will feed to the physical hardware in each chunk. This can be converted to milliseconds of audio with the following equation:</p>
<p><b>ms = (int) ((((Sint64) frames) * 1000) / spec.freq);</b></p>
<p>Buffer size is only important if you need low-level control over the audio playback timing. Most apps do not need this.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>the instance ID of the device to query.</dd> 
<dt><i>spec</i></dt> 
<dd>on return, will be filled with device details.</dd> 
<dt><i>sample_frames</i></dt> 
<dd>pointer to store device buffer size, in sample frames. Can be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
