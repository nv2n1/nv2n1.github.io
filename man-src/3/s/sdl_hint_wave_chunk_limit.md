---
title: "SDL_HINT_WAVE_CHUNK_LIMIT(3)"
name: "sdl_hint_wave_chunk_limit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_wave_chunk_limit/"
description: "SDL_HINT_WAVE_CHUNK_LIMIT – A variable controlling the maximum number of chunks in a WAVE file."
---

<p>SDL_HINT_WAVE_CHUNK_LIMIT – A variable controlling the maximum number of chunks in a WAVE file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WAVE_CHUNK_LIMIT "SDL_WAVE_CHUNK_LIMIT"</code></pre><h2>DESCRIPTION</h2>
<p>This sets an upper bound on the number of chunks in a WAVE file to avoid wasting time on malformed or corrupt WAVE files. This defaults to &quot;10000&quot;.</p>
<p>This hint should be set before calling <b>SDL_LoadWAV</b>() or <b>SDL_LoadWAV_IO</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
