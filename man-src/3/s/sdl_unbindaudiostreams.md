---
title: "SDL_UnbindAudioStreams(3)"
name: "sdl_unbindaudiostreams"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unbindaudiostreams/"
description: "SDL_UnbindAudioStreams – Unbind a list of audio streams from their audio devices."
---

<p>SDL_UnbindAudioStreams – Unbind a list of audio streams from their audio devices.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
void SDL_UnbindAudioStreams(SDL_AudioStream * const *streams, int num_streams);</code></pre><h2>DESCRIPTION</h2>
<p>The streams being unbound do not all have to be on the same device. All streams on the same device will be unbound atomically (data will stop flowing through all unbound streams on the same device at the same time).</p>
<p>Unbinding a stream that isn't bound to a device is a legal no-op.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>streams</i></dt> 
<dd>an array of audio streams to unbind. Can be NULL or contain NULL.</dd> 
<dt><i>num_streams</i></dt> 
<dd>number streams listed in the <b>streams</b> array.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BindAudioStreams</b>(3)</p>
