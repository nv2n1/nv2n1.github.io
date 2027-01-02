---
title: "SDL::Mixer::MixChunk(3)"
name: "sdl-mixer-mixchunk"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-mixer-mixchunk/"
description: "SDL::Mixer::MixChunk – SDL Bindings for structure SDL_MixChunk"
---

<p>SDL::Mixer::MixChunk -- SDL Bindings for structure SDL_MixChunk</p> <h2>CATEGORY</h2>
<p>Mixer, Structure</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL;
 use SDL::Mixer::MixChunk;
 my $mix_chunk = SDL::Mixer::Music::load_WAV('sample.wav');
 printf("length of audio data is %d bytes\n", $mix_chunk-&gt;alen);
 printf("volume is %d\n",                     $mix_chunk-&gt;volume);</code></pre><h2>DESCRIPTION</h2>
<p>Stores audio data in memory.</p>
<p><b>Note:</b> It's a bad idea to free a chunk that is still being played...</p> <h2>METHODS</h2> <h3>alen</h3>
<p>length of audio data in bytes</p> <h3>volume</h3>
<p>Per-sample volume, 0-128 (normally &quot;MIX_MAX_VOLUME&quot; after loading)</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
