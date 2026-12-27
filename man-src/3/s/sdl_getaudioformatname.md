---
title: "SDL_GetAudioFormatName(3)"
name: "sdl_getaudioformatname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudioformatname/"
description: "SDL_GetAudioFormatName – Get the human readable name of an audio format."
---

<p>SDL_GetAudioFormatName – Get the human readable name of an audio format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
const char * SDL_GetAudioFormatName(SDL_AudioFormat format);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>the audio format to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the human readable name of the specified audio format or <b></b>&quot;<b>SDL_AUDIO_UNKNOWN</b>&quot; if the format isn't recognized.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
