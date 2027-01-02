---
title: "MIX_GetGroupMixer(3)"
name: "mix_getgroupmixer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_getgroupmixer/"
description: "MIX_GetGroupMixer – Get the MIX_Mixer that owns a MIX_Group."
---

<p>MIX_GetGroupMixer – Get the <b>MIX_Mixer</b> that owns a <b>MIX_Group</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
MIX_Mixer * MIX_GetGroupMixer(MIX_Group *group);</code></pre><h2>DESCRIPTION</h2>
<p>This is the mixer pointer that was passed to <b>MIX_CreateGroup</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>group</i></dt> 
<dd>the group to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the mixer associated with the group, or NULL on error; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
