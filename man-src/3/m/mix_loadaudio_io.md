---
title: "MIX_LoadAudio_IO(3)"
name: "mix_loadaudio_io"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_loadaudio_io/"
description: "MIX_LoadAudio_IO – Load audio for playback from an SDL_IOStream."
---

<p>MIX_LoadAudio_IO – Load audio for playback from an SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Audio * MIX_LoadAudio_IO(MIX_Mixer *mixer, SDL_IOStream *io, bool predecode, bool closeio);</code></pre><h2>DESCRIPTION</h2>
<p>In normal usage, apps should load audio once, maybe at startup, then play it multiple times.</p>
<p>When loading audio, it will be cached fully in RAM in its original data format. Each time it plays, the data will be decoded. For example, an MP3 will be stored in memory in MP3 format and be decompressed on the fly during playback. This is a tradeoff between i/o overhead and memory usage.</p>
<p>If <b>predecode</b> is true, the data will be decompressed during load and stored as raw PCM data. This might dramatically increase loading time and memory usage, but there will be no need to decompress data during playback.</p>
<p>(One could also use <b>MIX_SetTrackIOStream</b>() to bypass loading the data into RAM upfront at all, but this offers still different tradeoffs. The correct approach depends on the app's needs and employing different approaches in different situations can make sense.)</p>
<p><b>MIX_Audio</b> objects can be shared between mixers. This function takes a <b>MIX_Mixer</b>, to imply this is the most likely place it will be used and loading should try to match its audio format, but the resulting audio can be used elsewhere. If <b>mixer</b> is NULL, SDL_mixer will set reasonable defaults.</p>
<p>Once a <b>MIX_Audio</b> is created, it can be assigned to a <b>MIX_Track</b> with <b>MIX_SetTrackAudio</b>(), or played without any management with <b>MIX_PlayAudio</b>().</p>
<p>When done with a <b>MIX_Audio</b>, it can be freed with <b>MIX_DestroyAudio</b>().</p>
<p>This function loads data from an SDL_IOStream. There is also a version that loads from a path on the filesystem <b></b>(<b>MIX_LoadAudio</b>()), and one that accepts properties for ultimate control <b></b>(<b>MIX_LoadAudioWithProperties</b>()).</p>
<p>The SDL_IOStream provided must be able to seek, or loading will fail. If the stream can't seek (data is coming from an HTTP connection, etc), consider caching the data to memory or disk first and creating a new stream to read from there.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>a mixer this audio is intended to be used with. May be NULL.</dd> 
<dt><i>io</i></dt> 
<dd>the SDL_IOStream to load data from.</dd> 
<dt><i>predecode</i></dt> 
<dd>if true, data will be fully uncompressed before returning.</dd> 
<dt><i>closeio</i></dt> 
<dd>true if SDL_mixer should close <b>io</b> before returning (success or failure).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an audio object that can be used to make sound on a mixer, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_DestroyAudio</b>(3), <b>MIX_SetTrackAudio</b>(3), <b>MIX_LoadAudio</b>(3), <b>MIX_LoadAudioWithProperties</b>(3)</p>
