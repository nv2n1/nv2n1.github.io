---
title: "MIX_DestroyGroup(3)"
name: "mix_destroygroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_destroygroup/"
description: "MIX_DestroyGroup – Destroy a mixing group."
---

<p>MIX_DestroyGroup – Destroy a mixing group.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
void MIX_DestroyGroup(MIX_Group *group);</code></pre><h2>DESCRIPTION</h2>
<p>Any tracks currently assigned to this group will be reassigned to the mixer's internal default group.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>group</i></dt> 
<dd>the mixing group to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_CreateGroup</b>(3)</p>
