---
title: "SDL_SetAudioStreamFrequencyRatio(3)"
name: "sdl_setaudiostreamfrequencyratio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setaudiostreamfrequencyratio/"
description: "SDL_SetAudioStreamFrequencyRatio – Change the frequency ratio of an audio stream."
---

<p>SDL_SetAudioStreamFrequencyRatio – Change the frequency ratio of an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_SetAudioStreamFrequencyRatio(SDL_AudioStream *stream, float ratio);</code></pre><h2>DESCRIPTION</h2>
<p>The frequency ratio is used to adjust the rate at which input data is consumed. Changing this effectively modifies the speed and pitch of the audio. A value greater than 1.0f will play the audio faster, and at a higher pitch. A value less than 1.0f will play the audio slower, and at a lower pitch. 1.0f means play at normal speed.</p>
<p>This is applied during <b>SDL_GetAudioStreamData</b>, and can be continuously changed to create various effects.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the stream on which the frequency ratio is being changed.</dd> 
<dt><i>ratio</i></dt> 
<dd>the frequency ratio. 1.0 is normal speed. Must be between 0.01 and 100.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, as it holds a stream-specific mutex while running.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAudioStreamFrequencyRatio</b>(3), <b>SDL_SetAudioStreamFormat</b>(3)</p>
