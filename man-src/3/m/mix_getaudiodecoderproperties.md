---
title: "MIX_GetAudioDecoderProperties(3)"
name: "mix_getaudiodecoderproperties"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_getaudiodecoderproperties/"
description: "MIX_GetAudioDecoderProperties – Get the properties associated with a MIX_AudioDecoder."
---

<p>MIX_GetAudioDecoderProperties – Get the properties associated with a <b>MIX_AudioDecoder</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
SDL_PropertiesID MIX_GetAudioDecoderProperties(MIX_AudioDecoder *audiodecoder);</code></pre><h2>DESCRIPTION</h2>
<p>SDL_mixer offers some properties of its own, but this can also be a convenient place to store app-specific data.</p>
<p>A SDL_PropertiesID is created the first time this function is called for a given <b>MIX_AudioDecoder</b>, if necessary.</p>
<p>The file-specific metadata exposed through this function is identical to those available through <b>MIX_GetAudioProperties</b>(). Please refer to that function's documentation for details.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>audiodecoder</i></dt> 
<dd>the audio decoder to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GetAudioProperties</b>(3)</p>
