---
title: "SDL_HINT_AUDIO_DEVICE_STREAM_ROLE(3)"
name: "sdl_hint_audio_device_stream_role"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_device_stream_role/"
description: "SDL_HINT_AUDIO_DEVICE_STREAM_ROLE – Specify an application role for an audio device."
---

<p>SDL_HINT_AUDIO_DEVICE_STREAM_ROLE – Specify an application role for an audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_DEVICE_STREAM_ROLE "SDL_AUDIO_DEVICE_STREAM_ROLE"</code></pre><h2>DESCRIPTION</h2>
<p>Some audio backends (such as Pipewire) allow you to describe the role of your audio stream. Among other things, this description might show up in a system control panel or software for displaying and manipulating media playback/recording graphs.</p>
<p>This hints lets you transmit that information to the OS. The contents of this hint are used while opening an audio device. You should use a string that describes your what your program is playing (Game, Music, Movie, etc...).</p>
<p>Setting this to &quot;&quot; or leaving it unset will have SDL use a reasonable default: &quot;Game&quot; or something similar.</p>
<p>Note that while this talks about audio streams, this is an OS-level concept, so it applies to a physical audio device in this case, and not an <b>SDL_AudioStream</b>, nor an SDL logical audio device.</p>
<p>For Windows WASAPI audio, the following roles are supported, and map to <b>AUDIO_STREAM_CATEGORY</b>:</p>
<p>• &quot;Other&quot; (default)</p>
<p>• &quot;Communications&quot; - Real-time communications, such as VOIP or chat</p>
<p>• &quot;Game&quot; - Game audio</p>
<p>• &quot;GameChat&quot; - Game chat audio, similar to &quot;Communications&quot; except that this will not attenuate other audio streams</p>
<p>• &quot;Movie&quot; - Music or sound with dialog</p>
<p>• &quot;Media&quot; - Music or sound without dialog</p>
<p>Android's AAudio target supports this hint as of SDL 3.4.4. Android does not support the exact same options as WASAPI, but for portability, will attempt to map these same strings to the <b>aaudio_usage_t</b> constants. For example, &quot;Movie&quot; and &quot;Media&quot; will both map to <b>AAUDIO_USAGE_MEDIA</b>, etc.</p>
<p>If your application applies its own echo cancellation, gain control, and noise reduction it should also set <b>SDL_HINT_AUDIO_DEVICE_RAW_STREAM</b>.</p>
<p>This hint should be set before an audio device is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
