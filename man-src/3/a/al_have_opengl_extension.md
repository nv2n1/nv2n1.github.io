---
title: "al_have_opengl_extension(3)"
name: "al_have_opengl_extension"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_have_opengl_extension/"
description: "al_have_opengl_extension – Allegro 5 API"
---

<p>al_have_opengl_extension – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_opengl.h&gt;
bool al_have_opengl_extension(const char *extension)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function is a helper to determine whether an OpenGL extension is available on the given display or not.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>bool packedpixels = al_have_opengl_extension(&quot;GL_EXT_packed_pixels&quot;);
    </pre> </dd>
</dl>
<p>If <i>packedpixels</i> is true then you can safely use the constants related to the packed pixels extension.</p>
<p>Returns true if the extension is available; false otherwise.</p>
