---
title: "MIX_TagTrack(3)"
name: "mix_tagtrack"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_tagtrack/"
description: "MIX_TagTrack – Assign an arbitrary tag to a track."
---

<p>MIX_TagTrack – Assign an arbitrary tag to a track.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_TagTrack(MIX_Track *track, const char *tag);</code></pre><h2>DESCRIPTION</h2>
<p>A tag can be any valid C string in UTF-8 encoding. It can be useful to group tracks in various ways. For example, everything in-game might be marked as &quot;game&quot;, so when the user brings up the settings menu, the app can pause all tracks involved in gameplay at once, but keep background music and menu sound effects running.</p>
<p>A track can have as many tags as desired, until the machine runs out of memory.</p>
<p>It's legal to add the same tag to a track more than once; the extra attempts will report success but not change anything.</p>
<p>Tags can later be removed with <b>MIX_UntagTrack</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to add a tag to.</dd> 
<dt><i>tag</i></dt> 
<dd>the tag to add.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_UntagTrack</b>(3)</p>
