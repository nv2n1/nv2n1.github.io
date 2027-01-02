---
title: "MIX_GetTrack3DPosition(3)"
name: "mix_gettrack3dposition"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_gettrack3dposition/"
description: "MIX_GetTrack3DPosition – Get a track's current position in 3D space."
---

<p>MIX_GetTrack3DPosition – Get a track's current position in 3D space.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_GetTrack3DPosition(MIX_Track *track, MIX_Point3D *position);</code></pre><h2>DESCRIPTION</h2>
<p>If 3D positioning isn't enabled for this track, through a call to <b>MIX_SetTrack3DPosition</b>(), this will return (0,0,0).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track to query.</dd> 
<dt><i>position</i></dt> 
<dd>on successful return, will contain the track's position.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_SetTrack3DPosition</b>(3)</p>
