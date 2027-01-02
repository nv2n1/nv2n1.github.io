---
title: "MIX_GetTaggedTracks(3)"
name: "mix_gettaggedtracks"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_gettaggedtracks/"
description: "MIX_GetTaggedTracks – Get all tracks with a specific tag."
---

<p>MIX_GetTaggedTracks – Get all tracks with a specific tag.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Track ** MIX_GetTaggedTracks(MIX_Mixer *mixer, const char *tag, int *count);</code></pre><h2>DESCRIPTION</h2>
<p>Tracks are not provided in any guaranteed order.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer to query.</dd> 
<dt><i>tag</i></dt> 
<dd>the tag to search.</dd> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of tracks returned, can be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an array of the tracks, NULL-terminated, or NULL on failure; call SDL_GetError() for more information. The returned pointer should be freed with SDL_free() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
