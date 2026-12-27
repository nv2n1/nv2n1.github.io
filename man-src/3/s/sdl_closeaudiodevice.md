---
title: "SDL_CloseAudioDevice(3)"
name: "sdl_closeaudiodevice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_closeaudiodevice/"
description: "SDL_CloseAudioDevice – Close a previously-opened audio device."
---

<p>SDL_CloseAudioDevice – Close a previously-opened audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
void SDL_CloseAudioDevice(SDL_AudioDeviceID devid);</code></pre><h2>DESCRIPTION</h2>
<p>The application should close open audio devices once they are no longer needed.</p>
<p>This function may block briefly while pending audio data is played by the hardware, so that applications don't drop the last buffer of data they supplied if terminating immediately afterwards.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>an audio device id previously returned by <b>SDL_OpenAudioDevice</b>().  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenAudioDevice</b>(3)</p>
