---
title: "SDL_AudioStreamCallback(3)"
name: "sdl_audiostreamcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audiostreamcallback/"
description: "SDL_AudioStreamCallback – A callback that fires when data passes through an SDL_AudioStream."
---

<p>SDL_AudioStreamCallback – A callback that fires when data passes through an <b>SDL_AudioStream</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
typedef void (SDLCALL *SDL_AudioStreamCallback)(void *userdata, SDL_AudioStream *stream, int additional_amount, int total_amount);</code></pre><h2>DESCRIPTION</h2>
<p>Apps can (optionally) register a callback with an audio stream that is called when data is added with <b>SDL_PutAudioStreamData</b>, or requested with <b>SDL_GetAudioStreamData</b>.</p>
<p>Two values are offered here: one is the amount of additional data needed to satisfy the immediate request (which might be zero if the stream already has enough data queued) and the other is the total amount being requested. In a Get call triggering a Put callback, these values can be different. In a Put call triggering a Get callback, these values are always the same.</p>
<p>Byte counts might be slightly overestimated due to buffering or resampling, and may change from call to call.</p>
<p>This callback is not required to do anything. Generally this is useful for adding/reading data on demand, and the app will often put/get data as appropriate, but the system goes on with the data currently available to it if this callback does nothing.</p>
<p>Do not call <b>SDL_DestroyAudioStream</b>() on <b>stream</b> during this callback.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the SDL audio stream associated with this callback.</dd> 
<dt><i>additional_amount</i></dt> 
<dd>the amount of data, in bytes, that is needed right now.</dd> 
<dt><i>total_amount</i></dt> 
<dd>the total amount of data requested, in bytes, that is requested or available.</dd> 
<dt><i>userdata</i></dt> 
<dd>an opaque pointer provided by the app for their personal use.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This callbacks may run from any thread, so if you need to protect shared data, you should use <b>SDL_LockAudioStream</b> to serialize access; this lock will be held before your callback is called, so your callback does not need to manage the lock explicitly.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAudioStreamGetCallback</b>(3), <b>SDL_SetAudioStreamPutCallback</b>(3)</p>
