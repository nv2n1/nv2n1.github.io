---
title: "MIX_CreateGroup(3)"
name: "mix_creategroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_creategroup/"
description: "MIX_CreateGroup – Create a mixing group."
---

<p>MIX_CreateGroup – Create a mixing group.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Group * MIX_CreateGroup(MIX_Mixer *mixer);</code></pre><h2>DESCRIPTION</h2>
<p>Tracks are assigned to a mixing group (or if unassigned, they live in a mixer's internal default group). All tracks in a group are mixed together and the app can access this mixed data before it is mixed with all other groups to produce the final output.</p>
<p>This can be a useful feature, but is completely optional; apps can ignore mixing groups entirely and still have a full experience with SDL_mixer.</p>
<p>After creating a group, assign tracks to it with <b>MIX_SetTrackGroup</b>(). Use <b>MIX_SetGroupPostMixCallback</b>() to access the group's mixed data.</p>
<p>A mixing group can be destroyed with <b>MIX_DestroyGroup</b>() when no longer needed. Destroying the mixer will also destroy all its still-existing mixing groups.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mixer</i></dt> 
<dd>the mixer on which to create a mixing group.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a newly-created mixing group, or NULL on error; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_DestroyGroup</b>(3), <b>MIX_SetTrackGroup</b>(3), <b>MIX_SetGroupPostMixCallback</b>(3)</p>
