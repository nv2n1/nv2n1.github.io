---
title: "SDL_GetAudioStreamQueued(3)"
name: "sdl_getaudiostreamqueued"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudiostreamqueued/"
description: "SDL_GetAudioStreamQueued – Get the number of bytes currently queued."
---

<p>SDL_GetAudioStreamQueued – Get the number of bytes currently queued.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
int SDL_GetAudioStreamQueued(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>This is the number of bytes put into a stream as input, not the number that can be retrieved as output. Because of several details, it's not possible to calculate one number directly from the other. If you need to know how much usable data can be retrieved right now, you should use <b>SDL_GetAudioStreamAvailable</b>() and not this function.</p>
<p>Note that audio streams can change their input format at any time, even if there is still data queued in a different format, so the returned byte count will not necessarily match the number of _sample frames_ available. Users of this API should be aware of format changes they make when feeding a stream and plan accordingly.</p>
<p>Queued data is not converted until it is consumed by <b>SDL_GetAudioStreamData</b>, so this value should be representative of the exact data that was put into the stream.</p>
<p>If the stream has so much data that it would overflow an int, the return value is clamped to a maximum value, but no queued data is lost; if there are gigabytes of data queued, the app might need to read some of it with <b>SDL_GetAudioStreamData</b> before this function's return value is no longer clamped.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes queued or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_PutAudioStreamData</b>(3), <b>SDL_ClearAudioStream</b>(3)</p>
