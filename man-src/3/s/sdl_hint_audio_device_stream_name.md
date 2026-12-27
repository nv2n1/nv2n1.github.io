---
title: "SDL_HINT_AUDIO_DEVICE_STREAM_NAME(3)"
name: "sdl_hint_audio_device_stream_name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_device_stream_name/"
description: "SDL_HINT_AUDIO_DEVICE_STREAM_NAME – Specify an audio stream name for an audio device."
---

<p>SDL_HINT_AUDIO_DEVICE_STREAM_NAME – Specify an audio stream name for an audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_DEVICE_STREAM_NAME "SDL_AUDIO_DEVICE_STREAM_NAME"</code></pre><h2>DESCRIPTION</h2>
<p>Some audio backends (such as PulseAudio) allow you to describe your audio stream. Among other things, this description might show up in a system control panel that lets the user adjust the volume on specific audio streams instead of using one giant master volume slider.</p>
<p>This hints lets you transmit that information to the OS. The contents of this hint are used while opening an audio device. You should use a string that describes your what your program is playing (&quot;audio stream&quot; is probably sufficient in many cases, but this could be useful for something like &quot;team chat&quot; if you have a headset playing VoIP audio separately).</p>
<p>Setting this to &quot;&quot; or leaving it unset will have SDL use a reasonable default: &quot;audio stream&quot; or something similar.</p>
<p>Note that while this talks about audio streams, this is an OS-level concept, so it applies to a physical audio device in this case, and not an <b>SDL_AudioStream</b>, nor an SDL logical audio device.</p>
<p>This hint should be set before an audio device is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
