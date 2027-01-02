---
title: "MIX_SetTrackGroup(3)"
name: "mix_settrackgroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrackgroup/"
description: "MIX_SetTrackGroup – Assign a track to a mixing group."
---

<p>MIX_SetTrackGroup – Assign a track to a mixing group.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrackGroup(MIX_Track *track, MIX_Group *group);</code></pre><h2>DESCRIPTION</h2>
<p>All tracks in a group are mixed together, and that output is made available to the app before it is mixed into the final output.</p>
<p>Tracks can only be in one group at a time, and the track and group must have been created on the same <b>MIX_Mixer</b>.</p>
<p>Setting a track to a NULL group will remove it from any app-created groups, and reassign it to the mixer's internal default group.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to set mixing group assignment.</dd> 
<dt><i>group</i></dt> 
<dd>the new mixing group to assign to. May be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_CreateGroup</b>(3), <b>MIX_SetGroupPostMixCallback</b>(3)</p>
