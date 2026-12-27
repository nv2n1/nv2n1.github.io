---
title: "SDL_HINT_AUDIO_DEVICE_RAW_STREAM(3)"
name: "sdl_hint_audio_device_raw_stream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_device_raw_stream/"
description: "SDL_HINT_AUDIO_DEVICE_RAW_STREAM – Specify whether this audio device should do audio processing."
---

<p>SDL_HINT_AUDIO_DEVICE_RAW_STREAM – Specify whether this audio device should do audio processing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_DEVICE_RAW_STREAM "SDL_AUDIO_DEVICE_RAW_STREAM"</code></pre><h2>DESCRIPTION</h2>
<p>Some operating systems perform echo cancellation, gain control, and noise reduction as needed. If your application already handles these, you can set this hint to prevent the OS from doing additional audio processing.</p>
<p>This corresponds to the WASAPI audio option <b>AUDCLNT_STREAMOPTIONS_RAW</b>.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: audio processing can be done by the OS. (default)</p>
<p>• &quot;1&quot;: audio processing is done by the application.</p>
<p>This hint should be set before an audio device is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
