---
title: "SDL_BindAudioStream(3)"
name: "sdl_bindaudiostream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bindaudiostream/"
description: "SDL_BindAudioStream – Bind a single audio stream to an audio device."
---

<p>SDL_BindAudioStream – Bind a single audio stream to an audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_BindAudioStream(SDL_AudioDeviceID devid, SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>This is a convenience function, equivalent to calling <b>SDL_BindAudioStreams(devid, &amp;stream, 1)</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>an audio device to bind a stream to.</dd> 
<dt><i>stream</i></dt> 
<dd>an audio stream to bind to a device.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BindAudioStreams</b>(3), <b>SDL_UnbindAudioStream</b>(3), <b>SDL_GetAudioStreamDevice</b>(3)</p>
