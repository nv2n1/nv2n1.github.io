---
title: "MIX_SetGroupPostMixCallback(3)"
name: "mix_setgrouppostmixcallback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_setgrouppostmixcallback/"
description: "MIX_SetGroupPostMixCallback – Set a callback that fires when a mixer group has completed mixing."
---

<p>MIX_SetGroupPostMixCallback – Set a callback that fires when a mixer group has completed mixing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetGroupPostMixCallback(MIX_Group *group, MIX_GroupMixCallback cb, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>After all playing tracks in a mixer group have pulled in more data from their inputs, transformed it, and mixed together into a single buffer, a callback can be fired. This lets an app view the data at the last moment that it is still a part of this group. It can also change the data in any way it pleases during this callback, and the mixer will continue as if this data came directly from the group's mix buffer.</p>
<p>Each group has its own unique callback. Tracks that aren't in an explicit <b>MIX_Group</b> are mixed in an internal grouping that is not available to the app.</p>
<p>Passing a NULL callback here is legal; it disables this group's callback.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>group</i></dt> 
<dd>the mixing group to assign this callback to.</dd> 
<dt><i>cb</i></dt> 
<dd>the function to call when the group mixes. May be NULL.</dd> 
<dt><i>userdata</i></dt> 
<dd>an opaque pointer provided to the callback for its own personal use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GroupMixCallback</b>(3type)</p>
