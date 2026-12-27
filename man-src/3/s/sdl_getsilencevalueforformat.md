---
title: "SDL_GetSilenceValueForFormat(3)"
name: "sdl_getsilencevalueforformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsilencevalueforformat/"
description: "SDL_GetSilenceValueForFormat – Get the appropriate memset value for silencing an audio format."
---

<p>SDL_GetSilenceValueForFormat – Get the appropriate memset value for silencing an audio format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
int SDL_GetSilenceValueForFormat(SDL_AudioFormat format);</code></pre><h2>DESCRIPTION</h2>
<p>The value returned by this function can be used as the second argument to memset (or <b>SDL_memset</b>) to set an audio buffer in a specific format to silence.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>the audio data format to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a byte value that can be passed to memset.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
