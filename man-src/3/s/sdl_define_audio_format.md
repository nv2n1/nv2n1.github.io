---
title: "SDL_DEFINE_AUDIO_FORMAT(3)"
name: "sdl_define_audio_format"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_define_audio_format/"
description: "SDL_DEFINE_AUDIO_FORMAT – Define an SDL_AudioFormat value."
---

<p>SDL_DEFINE_AUDIO_FORMAT – Define an <b>SDL_AudioFormat</b> value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
#define SDL_DEFINE_AUDIO_FORMAT(signed, bigendian, flt, size) \
    (((Uint16)(signed) &lt;&lt; 15) | ((Uint16)(bigendian) &lt;&lt; 12) | ((Uint16)(flt) &lt;&lt; 8) | ((size) &amp; SDL_AUDIO_MASK_BITSIZE))</code></pre><h2>DESCRIPTION</h2>
<p>SDL does not support custom audio formats, so this macro is not of much use externally, but it can be illustrative as to what the various bits of an <b>SDL_AudioFormat</b> mean.</p>
<p>For example, <b>SDL_AUDIO_S32LE</b> looks like this:</p>

<dl> 
 
<dd> <pre>SDL_DEFINE_AUDIO_FORMAT(1, 0, 0, 32)
    </pre> </dd>
</dl> <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>signed</i></dt> 
<dd>1 for signed data, 0 for unsigned data.</dd> 
<dt><i>bigendian</i></dt> 
<dd>1 for bigendian data, 0 for littleendian data.</dd> 
<dt><i>flt</i></dt> 
<dd>1 for floating point data, 0 for integer data.</dd> 
<dt><i>size</i></dt> 
<dd>number of bits per sample.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a format value in the style of <b>SDL_AudioFormat</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
