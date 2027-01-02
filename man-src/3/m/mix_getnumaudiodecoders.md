---
title: "MIX_GetNumAudioDecoders(3)"
name: "mix_getnumaudiodecoders"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_getnumaudiodecoders/"
description: "MIX_GetNumAudioDecoders – Report the number of audio decoders available for use."
---

<p>MIX_GetNumAudioDecoders – Report the number of audio decoders available for use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
int MIX_GetNumAudioDecoders(void);</code></pre><h2>DESCRIPTION</h2>
<p>An audio decoder is what turns specific audio file formats into usable PCM data. For example, there might be an MP3 decoder, or a WAV decoder, etc. SDL_mixer probably has several decoders built in.</p>
<p>The return value can be used to call <b>MIX_GetAudioDecoder</b>() in a loop.</p>
<p>The number of decoders available is decided during <b>MIX_Init</b>() and does not change until the library is deinitialized.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the number of decoders available.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GetAudioDecoder</b>(3)</p>
