---
title: "SDL_AudioPostmixCallback(3)"
name: "sdl_audiopostmixcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audiopostmixcallback/"
description: "SDL_AudioPostmixCallback – A callback that fires when data is about to be fed to an audio device."
---

<p>SDL_AudioPostmixCallback – A callback that fires when data is about to be fed to an audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
typedef void (SDLCALL *SDL_AudioPostmixCallback)(void *userdata, const SDL_AudioSpec *spec, float *buffer, int buflen);</code></pre><h2>DESCRIPTION</h2>
<p>This is useful for accessing the final mix, perhaps for writing a visualizer or applying a final effect to the audio data before playback.</p>
<p>This callback should run as quickly as possible and not block for any significant time, as this callback delays submission of data to the audio device, which can cause audio playback problems.</p>
<p>The postmix callback _must_ be able to handle any audio data format specified in <b>spec</b>, which can change between callbacks if the audio device changed. However, this only covers frequency and channel count; data is always provided here in <b>SDL_AUDIO_F32</b> format.</p>
<p>The postmix callback runs _after_ logical device gain and audiostream gain have been applied, which is to say you can make the output data louder at this point than the gain settings would suggest.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>a pointer provided by the app through <b>SDL_SetAudioPostmixCallback</b>, for its own use.</dd> 
<dt><i>spec</i></dt> 
<dd>the current format of audio that is to be submitted to the audio device.</dd> 
<dt><i>buffer</i></dt> 
<dd>the buffer of audio samples to be submitted. The callback can inspect and/or modify this data.</dd> 
<dt><i>buflen</i></dt> 
<dd>the size of <b>buffer</b> in bytes.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This will run from a background thread owned by SDL. The application is responsible for locking resources the callback touches that need to be protected.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAudioPostmixCallback</b>(3)</p>
