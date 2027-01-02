---
title: "OpenGL::Shader::CG(3)"
name: "opengl-shader-cg"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opengl-shader-cg/"
description: "OpenGL::Shader::CG – plug-in module for use with OpenGL::Shader"
---

<p>OpenGL::Shader::CG – plug-in module for use with OpenGL::Shader</p> <h2>SYNOPSIS</h2>
<pre><code>  ##########
  # Instantiate a shader
  use OpenGL::Shader;
  my $shdr = OpenGL::Shader-&gt;new('CG');
  # See docs in OpenGL/Shader/Common.pm</code></pre><h2>DESCRIPTION</h2>
<p>This is a plug-in module for use with the OpenGL::Shader. While it may be called directly, it will more often be called by the OpenGL::Shader abstraction module.</p>
<p>This is a subclass of the OpenGL::Shader::Objects module.</p> <h2>AUTHOR</h2>
<p>Bob &quot;grafman&quot; Free - grafman@graphcomp.com. Copyright 2007 Graphcomp - ALL RIGHTS RESERVED</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
