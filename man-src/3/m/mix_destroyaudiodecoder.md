---
title: "MIX_DestroyAudioDecoder(3)"
name: "mix_destroyaudiodecoder"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_destroyaudiodecoder/"
description: "MIX_DestroyAudioDecoder – Destroy the specified audio decoder."
---

<p>MIX_DestroyAudioDecoder – Destroy the specified audio decoder.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
void MIX_DestroyAudioDecoder(MIX_AudioDecoder *audiodecoder);</code></pre><h2>DESCRIPTION</h2>
<p>Destroying a NULL <b>MIX_AudioDecoder</b> is a legal no-op.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>audiodecoder</i></dt> 
<dd>the audio to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
