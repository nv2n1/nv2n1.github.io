---
title: "SDL_GetAudioStreamGain(3)"
name: "sdl_getaudiostreamgain"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudiostreamgain/"
description: "SDL_GetAudioStreamGain – Get the gain of an audio stream."
---

<p>SDL_GetAudioStreamGain – Get the gain of an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
float SDL_GetAudioStreamGain(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>The gain of a stream is its volume; a larger gain means a louder output, with a gain of zero being silence.</p>
<p>Audio streams default to a gain of 1.0f (no change in output).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the <b>SDL_AudioStream</b> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the gain of the stream or -1.0f on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, as it holds a stream-specific mutex while running.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAudioStreamGain</b>(3)</p>
