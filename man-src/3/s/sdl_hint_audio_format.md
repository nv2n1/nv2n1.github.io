---
title: "SDL_HINT_AUDIO_FORMAT(3)"
name: "sdl_hint_audio_format"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_format/"
description: "SDL_HINT_AUDIO_FORMAT – A variable controlling the default audio format."
---

<p>SDL_HINT_AUDIO_FORMAT – A variable controlling the default audio format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_FORMAT "SDL_AUDIO_FORMAT"</code></pre><h2>DESCRIPTION</h2>
<p>If the application doesn't specify the audio format when opening the device, this hint can be used to specify a default format that will be used.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;U8&quot;: Unsigned 8-bit audio</p>
<p>• &quot;S8&quot;: Signed 8-bit audio</p>
<p>• &quot;S16LE&quot;: Signed 16-bit little-endian audio</p>
<p>• &quot;S16BE&quot;: Signed 16-bit big-endian audio</p>
<p>• &quot;S16&quot;: Signed 16-bit native-endian audio (default)</p>
<p>• &quot;S32LE&quot;: Signed 32-bit little-endian audio</p>
<p>• &quot;S32BE&quot;: Signed 32-bit big-endian audio</p>
<p>• &quot;S32&quot;: Signed 32-bit native-endian audio</p>
<p>• &quot;F32LE&quot;: Floating point little-endian audio</p>
<p>• &quot;F32BE&quot;: Floating point big-endian audio</p>
<p>• &quot;F32&quot;: Floating point native-endian audio</p>
<p>This hint should be set before an audio device is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
