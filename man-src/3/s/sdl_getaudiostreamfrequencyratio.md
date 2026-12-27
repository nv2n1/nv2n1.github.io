---
title: "SDL_GetAudioStreamFrequencyRatio(3)"
name: "sdl_getaudiostreamfrequencyratio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudiostreamfrequencyratio/"
description: "SDL_GetAudioStreamFrequencyRatio – Get the frequency ratio of an audio stream."
---

<p>SDL_GetAudioStreamFrequencyRatio – Get the frequency ratio of an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
float SDL_GetAudioStreamFrequencyRatio(SDL_AudioStream *stream);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the <b>SDL_AudioStream</b> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the frequency ratio of the stream or 0.0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, as it holds a stream-specific mutex while running.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAudioStreamFrequencyRatio</b>(3)</p>
