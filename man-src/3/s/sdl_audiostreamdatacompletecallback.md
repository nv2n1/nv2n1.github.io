---
title: "SDL_AudioStreamDataCompleteCallback(3)"
name: "sdl_audiostreamdatacompletecallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audiostreamdatacompletecallback/"
description: "SDL_AudioStreamDataCompleteCallback – A callback that fires for completed SDL_PutAudioStreamDataNoCopy() data."
---

<p>SDL_AudioStreamDataCompleteCallback – A callback that fires for completed <b>SDL_PutAudioStreamDataNoCopy</b>() data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
typedef void (SDLCALL *SDL_AudioStreamDataCompleteCallback)(void *userdata, const void *buf, int buflen);</code></pre><h2>DESCRIPTION</h2>
<p>When using <b>SDL_PutAudioStreamDataNoCopy</b>() to provide data to an <b>SDL_AudioStream</b>, it's not safe to dispose of the data until the stream has completely consumed it. Often times it's difficult to know exactly when this has happened.</p>
<p>This callback fires once when the stream no longer needs the buffer, allowing the app to easily free or reuse it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an opaque pointer provided by the app for their personal use.</dd> 
<dt><i>buf</i></dt> 
<dd>the pointer provided to <b>SDL_PutAudioStreamDataNoCopy</b>().  </dd> 
<dt><i>buflen</i></dt> 
<dd>the size of buffer, in bytes, provided to <b>SDL_PutAudioStreamDataNoCopy</b>().  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This callbacks may run from any thread, so if you need to protect shared data, you should use <b>SDL_LockAudioStream</b> to serialize access; this lock will be held before your callback is called, so your callback does not need to manage the lock explicitly.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAudioStreamGetCallback</b>(3), <b>SDL_SetAudioStreamPutCallback</b>(3)</p>
