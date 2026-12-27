---
title: "SDL_SetAudioDeviceGain(3)"
name: "sdl_setaudiodevicegain"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setaudiodevicegain/"
description: "SDL_SetAudioDeviceGain – Change the gain of an audio device."
---

<p>SDL_SetAudioDeviceGain – Change the gain of an audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_SetAudioDeviceGain(SDL_AudioDeviceID devid, float gain);</code></pre><h2>DESCRIPTION</h2>
<p>The gain of a device is its volume; a larger gain means a louder output, with a gain of zero being silence.</p>
<p>Audio devices default to a gain of 1.0f (no change in output).</p>
<p>Physical devices may not have their gain changed, only logical devices, and this function will always return false when used on physical devices. While it might seem attractive to adjust several logical devices at once in this way, it would allow an app or library to interfere with another portion of the program's otherwise-isolated devices.</p>
<p>This is applied, along with any per-audiostream gain, during playback to the hardware, and can be continuously changed to create various effects. On recording devices, this will adjust the gain before passing the data into an audiostream; that recording audiostream can then adjust its gain further when outputting the data elsewhere, if it likes, but that second gain is not applied until the data leaves the audiostream again.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>the audio device on which to change gain.</dd> 
<dt><i>gain</i></dt> 
<dd>the gain. 1.0f is no change, 0.0f is silence.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, as it holds a stream-specific mutex while running.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAudioDeviceGain</b>(3)</p>
