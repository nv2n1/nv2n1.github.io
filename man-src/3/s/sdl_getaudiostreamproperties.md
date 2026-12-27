---
title: "SDL_GetAudioStreamProperties(3)"
name: "sdl_getaudiostreamproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudiostreamproperties/"
description: "SDL_GetAudioStreamProperties – Get the properties associated with an audio stream."
---

<p>SDL_GetAudioStreamProperties – Get the properties associated with an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
SDL_PropertiesID SDL_GetAudioStreamProperties(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>The application can hang any data it wants here, but the following properties are understood by SDL:</p>
<p>• <b>SDL_PROP_AUDIOSTREAM_AUTO_CLEANUP_BOOLEAN</b>: if true (the default), the stream be automatically cleaned up when the audio subsystem quits. If set to false, the streams will persist beyond that. This property is ignored for streams created through <b>SDL_OpenAudioDeviceStream</b>(), and will always be cleaned up. Streams that are not cleaned up will still be unbound from devices when the audio subsystem quits. This property was added in SDL 3.4.0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the <b>SDL_AudioStream</b> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
