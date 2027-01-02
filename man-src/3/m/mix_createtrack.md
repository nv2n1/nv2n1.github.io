---
title: "MIX_CreateTrack(3)"
name: "mix_createtrack"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_createtrack/"
description: "MIX_CreateTrack – Create a new track on a mixer."
---

<p>MIX_CreateTrack – Create a new track on a mixer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Track * MIX_CreateTrack(MIX_Mixer *mixer);</code></pre><h2>DESCRIPTION</h2>
<p>A track provides a single source of audio. All currently-playing tracks will be processed and mixed together to form the final output from the mixer.</p>
<p>There are no limits to the number of tracks one may create, beyond running out of memory, but in normal practice there are a small number of tracks that are reused between all loaded audio as appropriate.</p>
<p>Tracks are unique to a specific <b>MIX_Mixer</b> and can't be transferred between them.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer on which to create this track.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>MIX_Track</b> on success, NULL on error; call SDL_GetError() for more informations.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_DestroyTrack</b>(3)</p>
