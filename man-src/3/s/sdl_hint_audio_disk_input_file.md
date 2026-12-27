---
title: "SDL_HINT_AUDIO_DISK_INPUT_FILE(3)"
name: "sdl_hint_audio_disk_input_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_disk_input_file/"
description: "SDL_HINT_AUDIO_DISK_INPUT_FILE – Specify the input file when recording audio using the disk audio driver."
---

<p>SDL_HINT_AUDIO_DISK_INPUT_FILE – Specify the input file when recording audio using the disk audio driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_DISK_INPUT_FILE "SDL_AUDIO_DISK_INPUT_FILE"</code></pre><h2>DESCRIPTION</h2>
<p>This defaults to &quot;sdlaudio-in.raw&quot;</p>
<p>This hint should be set before an audio device is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
