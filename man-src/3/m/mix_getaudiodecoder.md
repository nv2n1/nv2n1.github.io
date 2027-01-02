---
title: "MIX_GetAudioDecoder(3)"
name: "mix_getaudiodecoder"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_getaudiodecoder/"
description: "MIX_GetAudioDecoder – Report the name of a specific audio decoders."
---

<p>MIX_GetAudioDecoder – Report the name of a specific audio decoders.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
const char * MIX_GetAudioDecoder(int index);</code></pre><h2>DESCRIPTION</h2>
<p>An audio decoder is what turns specific audio file formats into usable PCM data. For example, there might be an MP3 decoder, or a WAV decoder, etc. SDL_mixer probably has several decoders built in.</p>
<p>The names are capital English letters and numbers, low-ASCII. They don't necessarily map to a specific file format; Some decoders, like &quot;XMP&quot; operate on multiple file types, and more than one decoder might handle the same file type, like &quot;DRMP3&quot; vs &quot;MPG123&quot;. Note that in that last example, neither decoder is called &quot;MP3&quot;.</p>
<p>The index of a specific decoder is decided during <b>MIX_Init</b>() and does not change until the library is deinitialized. Valid indices are between zero and the return value of <b>MIX_GetNumAudioDecoders</b>().</p>
<p>The returned pointer is const memory owned by SDL_mixer; do not free it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>index</i></dt> 
<dd>the index of the decoder to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a UTF-8 (really, ASCII) string of the decoder's name, or NULL if <b>index</b> is invalid.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GetNumAudioDecoders</b>(3)</p>
