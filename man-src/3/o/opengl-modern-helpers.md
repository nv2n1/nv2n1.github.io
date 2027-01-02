---
title: "OpenGL::Modern::Helpers(3)"
name: "opengl-modern-helpers"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opengl-modern-helpers/"
description: "OpenGL::Modern::Helpers – example usage of raw pointers from perl"
---

<p>OpenGL::Modern::Helpers – example usage of raw pointers from perl</p> <h2>OpenGL::Modern API Implementation</h2>
<p>This module existed to support the use of the OpenGL::Modern package for OpenGL bindings by documenting details of the implementation and giving example routines showing the use from perl.</p>
<p>OpenGL::Modern is an XS module providings bindings to the C OpenGL library for graphics. As of 0.0403, it now has &quot;_p&quot; bindings for all functions with pointers that have metadata in the OpenGL XML registry (see &lt;https://raw.githubusercontent.com/KhronosGroup/OpenGL-Registry/refs/heads/main/xml/gl.xml&gt;). All of the &quot;helper&quot; versions of routines that implemented &quot;_p&quot; versions on top of &quot;_c&quot; versions now just import and re-export the native &quot;_p&quot; versions.</p>
<p>See the automatically-generated documentation in OpenGL::Modern for interfaces for all OpenGL functions that are bound, which is pretty much all of them, since the list comes from GLEW. Some only have &quot;_c&quot; bindings as noted above, due to incomplete metadata in the registry. Since that is largely only true for routines that were removed in 3.2+ &quot;core&quot; profiles, that is unlikely to change.</p>
