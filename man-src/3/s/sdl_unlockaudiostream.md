---
title: "SDL_UnlockAudioStream(3)"
name: "sdl_unlockaudiostream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unlockaudiostream/"
description: "SDL_UnlockAudioStream – Unlock an audio stream for serialized access."
---

<p>SDL_UnlockAudioStream – Unlock an audio stream for serialized access.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_UnlockAudioStream(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>This unlocks an audio stream after a call to <b>SDL_LockAudioStream</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream to unlock.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>You should only call this from the same thread that previously called <b>SDL_LockAudioStream</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LockAudioStream</b>(3)</p>
