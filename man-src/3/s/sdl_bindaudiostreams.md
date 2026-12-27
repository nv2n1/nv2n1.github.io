---
title: "SDL_BindAudioStreams(3)"
name: "sdl_bindaudiostreams"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bindaudiostreams/"
description: "SDL_BindAudioStreams – Bind a list of audio streams to an audio device."
---

<p>SDL_BindAudioStreams – Bind a list of audio streams to an audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_BindAudioStreams(SDL_AudioDeviceID devid, SDL_AudioStream * const *streams, int num_streams);</code></pre><h2>DESCRIPTION</h2>
<p>Audio data will flow through any bound streams. For a playback device, data for all bound streams will be mixed together and fed to the device. For a recording device, a copy of recorded data will be provided to each bound stream.</p>
<p>Audio streams can only be bound to an open device. This operation is atomic--all streams bound in the same call will start processing at the same time, so they can stay in sync. Also: either all streams will be bound or none of them will be.</p>
<p>It is an error to bind an already-bound stream; it must be explicitly unbound first.</p>
<p>Binding a stream to a device will set its output format for playback devices, and its input format for recording devices, so they match the device's settings. The caller is welcome to change the other end of the stream's format at any time with <b>SDL_SetAudioStreamFormat</b>(). If the other end of the stream's format has never been set (the audio stream was created with a NULL audio spec), this function will set it to match the device end's format.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>an audio device to bind a stream to.</dd> 
<dt><i>streams</i></dt> 
<dd>an array of audio streams to bind.</dd> 
<dt><i>num_streams</i></dt> 
<dd>number streams listed in the <b>streams</b> array.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BindAudioStreams</b>(3), <b>SDL_UnbindAudioStream</b>(3), <b>SDL_GetAudioStreamDevice</b>(3)</p>
