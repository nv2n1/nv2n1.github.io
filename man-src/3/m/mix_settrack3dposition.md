---
title: "MIX_SetTrack3DPosition(3)"
name: "mix_settrack3dposition"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_settrack3dposition/"
description: "MIX_SetTrack3DPosition – Set a track's position in 3D space."
---

<p>MIX_SetTrack3DPosition – Set a track's position in 3D space.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_SetTrack3DPosition(MIX_Track *track, const MIX_Point3D *position);</code></pre><h2>DESCRIPTION</h2>
<p>(Please note that SDL_mixer is not intended to be a extremely powerful 3D API. It lacks 3D features that other APIs like OpenAL offer: there's no doppler effect, distance models, rolloff, etc. This is meant to be Good Enough for games that can use some positional sounds and can even take advantage of surround-sound configurations.)</p>
<p>If <b>position</b> is not NULL, this track will be switched into 3D positional mode. If <b>position</b> is NULL, this will disable positional mixing (both the full 3D spatialization of this function and forced-stereo mode of <b>MIX_SetTrackStereo</b>()).</p>
<p>In 3D positional mode, SDL_mixer will mix this track as if it were positioned in 3D space, including distance attenuation (quieter as it gets further from the listener) and spatialization (positioned on the correct speakers to suggest direction, either with stereo outputs or full surround sound).</p>
<p>For a mono speaker output, spatialization is effectively disabled but distance attenuation will still work, which is all you can really do with a single speaker.</p>
<p>The coordinate system operates like OpenGL or OpenAL: a &quot;right-handed&quot; coordinate system. See <b>MIX_Point3D</b> for the details.</p>
<p>The listener is always at coordinate (0,0,0) and can't be changed.</p>
<p>The track's input will be converted to mono (1 channel) so it can be rendered across the correct speakers.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>track</i></dt> 
<dd>the track for which to set 3D position.</dd> 
<dt><i>position</i></dt> 
<dd>the new 3D position for the track. May be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_GetTrack3DPosition</b>(3), <b>MIX_SetTrackStereo</b>(3)</p>
