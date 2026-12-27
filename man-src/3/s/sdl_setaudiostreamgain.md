---
title: "SDL_SetAudioStreamGain(3)"
name: "sdl_setaudiostreamgain"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setaudiostreamgain/"
description: "SDL_SetAudioStreamGain – Change the gain of an audio stream."
---

<p>SDL_SetAudioStreamGain – Change the gain of an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_SetAudioStreamGain(SDL_AudioStream *stream, float gain);</code></pre><h2>DESCRIPTION</h2>
<p>The gain of a stream is its volume; a larger gain means a louder output, with a gain of zero being silence.</p>
<p>Audio streams default to a gain of 1.0f (no change in output).</p>
<p>This is applied during <b>SDL_GetAudioStreamData</b>, and can be continuously changed to create various effects.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the stream on which the gain is being changed.</dd> 
<dt><i>gain</i></dt> 
<dd>the gain. 1.0f is no change, 0.0f is silence.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, as it holds a stream-specific mutex while running.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAudioStreamGain</b>(3)</p>
