---
title: "SDL_OpenAudioDeviceStream(3)"
name: "sdl_openaudiodevicestream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_openaudiodevicestream/"
description: "SDL_OpenAudioDeviceStream – Convenience function for straightforward audio init for the common case."
---

<p>SDL_OpenAudioDeviceStream – Convenience function for straightforward audio init for the common case.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
SDL_AudioStream * SDL_OpenAudioDeviceStream(SDL_AudioDeviceID devid, const SDL_AudioSpec *spec, SDL_AudioStreamCallback callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>If all your app intends to do is provide a single source of PCM audio, this function allows you to do all your audio setup in a single call.</p>
<p>This is also intended to be a clean means to migrate apps from SDL2.</p>
<p>This function will open an audio device, create a stream and bind it. Unlike other methods of setup, the audio device will be closed when this stream is destroyed, so the app can treat the returned <b>SDL_AudioStream</b> as the only object needed to manage audio playback.</p>
<p>Also unlike other functions, the audio device begins paused. This is to map more closely to SDL2-style behavior, since there is no extra step here to bind a stream to begin audio flowing. The audio device should be resumed with <b>SDL_ResumeAudioStreamDevice</b>().</p>
<p>This function works with both playback and recording devices.</p>
<p>The <b>spec</b> parameter represents the app's side of the audio stream. That is, for recording audio, this will be the output format, and for playing audio, this will be the input format. If spec is NULL, the system will choose the format, and the app can use <b>SDL_GetAudioStreamFormat</b>() to obtain this information later.</p>
<p>If you don't care about opening a specific audio device, you can (and probably _should_), use <b>SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK</b> for playback and <b>SDL_AUDIO_DEVICE_DEFAULT_RECORDING</b> for recording.</p>
<p>One can optionally provide a callback function; if NULL, the app is expected to queue audio data for playback (or unqueue audio data if capturing). Otherwise, the callback will begin to fire once the device is unpaused.</p>
<p>Destroying the returned stream with <b>SDL_DestroyAudioStream</b> will also close the audio device associated with this stream.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>an audio device to open, or <b>SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK</b> or <b>SDL_AUDIO_DEVICE_DEFAULT_RECORDING</b>.  </dd> 
<dt><i>spec</i></dt> 
<dd>the audio stream's data format. Can be NULL.</dd> 
<dt><i>callback</i></dt> 
<dd>a callback where the app will provide new data for playback, or receive new data for recording. Can be NULL, in which case the app will need to call <b>SDL_PutAudioStreamData</b> or <b>SDL_GetAudioStreamData</b> as necessary.</dd> 
<dt><i>userdata</i></dt> 
<dd>app-controlled pointer passed to callback. Can be NULL. Ignored if callback is NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an audio stream on success, ready to use, or NULL on failure; call <b>SDL_GetError</b>() for more information. When done with this stream, call <b>SDL_DestroyAudioStream</b> to free resources and close the device.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAudioStreamDevice</b>(3), <b>SDL_ResumeAudioStreamDevice</b>(3)</p>
