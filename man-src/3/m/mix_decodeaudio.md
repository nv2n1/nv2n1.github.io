---
title: "MIX_DecodeAudio(3)"
name: "mix_decodeaudio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_decodeaudio/"
description: "MIX_DecodeAudio – Decode more audio from a MIX_AudioDecoder."
---

<p>MIX_DecodeAudio – Decode more audio from a <b>MIX_AudioDecoder</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
int MIX_DecodeAudio(MIX_AudioDecoder *audiodecoder, void *buffer, int buflen, const SDL_AudioSpec *spec);</code></pre><h2>DESCRIPTION</h2>
<p>Data is decoded on demand in whatever format is requested. The format is permitted to change between calls.</p>
<p>This function will return the number of bytes decoded, which may be less than requested if there was an error or end-of-file. A return value of zero means the entire file was decoded, -1 means an unrecoverable error happened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>audiodecoder</i></dt> 
<dd>the decoder from which to retrieve more data.</dd> 
<dt><i>buffer</i></dt> 
<dd>the memory buffer to store decoded audio.</dd> 
<dt><i>buflen</i></dt> 
<dd>the maximum number of bytes to store to <b>buffer</b>.  </dd> 
<dt><i>spec</i></dt> 
<dd>the format that audio data will be stored to <b>buffer</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns number of bytes decoded, or -1 on error; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
