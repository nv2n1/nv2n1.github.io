---
title: "SDL_HINT_WAVE_RIFF_CHUNK_SIZE(3)"
name: "sdl_hint_wave_riff_chunk_size"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_wave_riff_chunk_size/"
description: "SDL_HINT_WAVE_RIFF_CHUNK_SIZE – A variable controlling how the size of the RIFF chunk affects the loading of a WAVE file."
---

<p>SDL_HINT_WAVE_RIFF_CHUNK_SIZE – A variable controlling how the size of the RIFF chunk affects the loading of a WAVE file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WAVE_RIFF_CHUNK_SIZE "SDL_WAVE_RIFF_CHUNK_SIZE"</code></pre><h2>DESCRIPTION</h2>
<p>The size of the RIFF chunk (which includes all the sub-chunks of the WAVE file) is not always reliable. In case the size is wrong, it's possible to just ignore it and step through the chunks until a fixed limit is reached.</p>
<p>Note that files that have trailing data unrelated to the WAVE file or corrupt files may slow down the loading process without a reliable boundary. By default, SDL stops after 10000 chunks to prevent wasting time. Use <b>SDL_HINT_WAVE_CHUNK_LIMIT</b> to adjust this value.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;force&quot; - Always use the RIFF chunk size as a boundary for the chunk search.</p>
<p>• &quot;ignorezero&quot; - Like &quot;force&quot;, but a zero size searches up to 4 GiB. (default)</p>
<p>• &quot;ignore&quot; - Ignore the RIFF chunk size and always search up to 4 GiB.</p>
<p>• &quot;maximum&quot; - Search for chunks until the end of file. (not recommended)</p>
<p>This hint should be set before calling <b>SDL_LoadWAV</b>() or <b>SDL_LoadWAV_IO</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
