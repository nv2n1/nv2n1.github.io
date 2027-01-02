---
title: "MIX_GetTrackTags(3)"
name: "mix_gettracktags"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_gettracktags/"
description: "MIX_GetTrackTags – Get the tags currently associated with a track."
---

<p>MIX_GetTrackTags – Get the tags currently associated with a track.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
char ** MIX_GetTrackTags(MIX_Track *track, int *count);</code></pre><h2>DESCRIPTION</h2>
<p>Tags are not provided in any guaranteed order.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to query.</dd> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of tags returned, can be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an array of the tags, NULL-terminated, or NULL on failure; call SDL_GetError() for more information. This is a single allocation that should be freed with SDL_free() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
