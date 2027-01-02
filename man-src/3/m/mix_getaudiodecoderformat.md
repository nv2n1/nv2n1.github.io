---
title: "MIX_GetAudioDecoderFormat(3)"
name: "mix_getaudiodecoderformat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_getaudiodecoderformat/"
description: "MIX_GetAudioDecoderFormat – Query the initial audio format of a MIX_AudioDecoder."
---

<p>MIX_GetAudioDecoderFormat – Query the initial audio format of a <b>MIX_AudioDecoder</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_GetAudioDecoderFormat(MIX_AudioDecoder *audiodecoder, SDL_AudioSpec *spec);</code></pre><h2>DESCRIPTION</h2>
<p>Note that some audio files can change format in the middle; some explicitly support this, but a more common example is two MP3 files concatenated together. In many cases, SDL_mixer will correctly handle these sort of files, but this function will only report the initial format a file uses.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>audiodecoder</i></dt> 
<dd>the audio decoder to query.</dd> 
<dt><i>spec</i></dt> 
<dd>on success, audio format details will be stored here.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
