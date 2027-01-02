---
title: "MIX_GetGroupProperties(3)"
name: "mix_getgroupproperties"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_getgroupproperties/"
description: "MIX_GetGroupProperties – Get the properties associated with a group."
---

<p>MIX_GetGroupProperties – Get the properties associated with a group.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
SDL_PropertiesID MIX_GetGroupProperties(MIX_Group *group);</code></pre><h2>DESCRIPTION</h2>
<p>Currently SDL_mixer assigns no properties of its own to a group, but this can be a convenient place to store app-specific data.</p>
<p>A SDL_PropertiesID is created the first time this function is called for a given group.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>group</i></dt> 
<dd>the group to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
