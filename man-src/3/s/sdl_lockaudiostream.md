---
title: "SDL_LockAudioStream(3)"
name: "sdl_lockaudiostream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_lockaudiostream/"
description: "SDL_LockAudioStream – Lock an audio stream for serialized access."
---

<p>SDL_LockAudioStream – Lock an audio stream for serialized access.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_LockAudioStream(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>Each <b>SDL_AudioStream</b> has an internal mutex it uses to protect its data structures from threading conflicts. This function allows an app to lock that mutex, which could be useful if registering callbacks on this stream.</p>
<p>One does not need to lock a stream to use in it most cases, as the stream manages this lock internally. However, this lock is held during callbacks, which may run from arbitrary threads at any time, so if an app needs to protect shared data during those callbacks, locking the stream guarantees that the callback is not running while the lock is held.</p>
<p>As this is just a wrapper over <b>SDL_LockMutex</b> for an internal lock; it has all the same attributes (recursive locks are allowed, etc).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream to lock.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UnlockAudioStream</b>(3)</p>
