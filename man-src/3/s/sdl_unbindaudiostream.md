---
title: "SDL_UnbindAudioStream(3)"
name: "sdl_unbindaudiostream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unbindaudiostream/"
description: "SDL_UnbindAudioStream – Unbind a single audio stream from its audio device."
---

<p>SDL_UnbindAudioStream – Unbind a single audio stream from its audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
void SDL_UnbindAudioStream(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>This is a convenience function, equivalent to calling <b>SDL_UnbindAudioStreams(&amp;stream, 1)</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>an audio stream to unbind from a device. Can be NULL.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BindAudioStream</b>(3)</p>
