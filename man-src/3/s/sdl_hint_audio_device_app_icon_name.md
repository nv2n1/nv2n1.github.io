---
title: "SDL_HINT_AUDIO_DEVICE_APP_ICON_NAME(3)"
name: "sdl_hint_audio_device_app_icon_name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_device_app_icon_name/"
description: "SDL_HINT_AUDIO_DEVICE_APP_ICON_NAME – Specify an application icon name for an audio device."
---

<p>SDL_HINT_AUDIO_DEVICE_APP_ICON_NAME – Specify an application icon name for an audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_DEVICE_APP_ICON_NAME "SDL_AUDIO_DEVICE_APP_ICON_NAME"</code></pre><h2>DESCRIPTION</h2>
<p>Some audio backends (such as Pulseaudio and Pipewire) allow you to set an XDG icon name for your application. Among other things, this icon might show up in a system control panel that lets the user adjust the volume on specific audio streams instead of using one giant master volume slider. Note that this is unrelated to the icon used by the windowing system, which may be set with <b>SDL_SetWindowIcon</b> (or via desktop file on Wayland).</p>
<p>Setting this to &quot;&quot; or leaving it unset will have SDL use a reasonable default, &quot;applications-games&quot;, which is likely to be installed. See https://specifications.freedesktop.org/icon-theme-spec/icon-theme-spec-latest.html and https://specifications.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html for the relevant XDG icon specs.</p>
<p>This hint should be set before an audio device is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
