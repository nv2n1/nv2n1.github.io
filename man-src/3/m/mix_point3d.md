---
title: "MIX_Point3D(3)"
name: "mix_point3d"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_point3d/"
description: "MIX_Point3D – 3D coordinates for MIX_SetTrack3DPosition."
---

<p>MIX_Point3D – 3D coordinates for <b>MIX_SetTrack3DPosition</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
typedef struct MIX_Point3D
{
    float x;  /**&lt; X coordinate (negative left, positive right). */
    float y;  /**&lt; Y coordinate (negative down, positive up). */
    float z;  /**&lt; Z coordinate (negative forward, positive back). */
} MIX_Point3D;</code></pre><h2>DESCRIPTION</h2>
<p>The coordinates use a &quot;right-handed&quot; coordinate system, like OpenGL and OpenAL.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_SetTrack3DPosition</b>(3)</p>
