---
title: "MIX_UntagTrack(3)"
name: "mix_untagtrack"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_untagtrack/"
description: "MIX_UntagTrack – Remove an arbitrary tag from a track."
---

<p>MIX_UntagTrack – Remove an arbitrary tag from a track.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
void MIX_UntagTrack(MIX_Track *track, const char *tag);</code></pre><h2>DESCRIPTION</h2>
<p>A tag can be any valid C string in UTF-8 encoding. It can be useful to group tracks in various ways. For example, everything in-game might be marked as &quot;game&quot;, so when the user brings up the settings menu, the app can pause all tracks involved in gameplay at once, but keep background music and menu sound effects running.</p>
<p>It's legal to remove a tag that the track doesn't have; this function doesn't report errors, so this simply does nothing.</p>
<p>Specifying a NULL tag will remove all tags on a track.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track from which to remove a tag.</dd> 
<dt><i>tag</i></dt> 
<dd>the tag to remove, or NULL to remove all current tags.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_TagTrack</b>(3)</p>
