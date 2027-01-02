---
title: "OpenGL::Shader(3)"
name: "opengl-shader"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opengl-shader/"
description: "OpenGL::Shader – abstraction for managing OpenGL shaders"
---

<p>OpenGL::Shader – abstraction for managing OpenGL shaders</p> <h2>SYNOPSIS</h2>
<pre><code>  ##########
  # Load and manage a shader
  use OpenGL(':all');
  use OpenGL::Shader;
  # Note: these APIs/methods requires a current GL context/window
  glutInit();
  glutInitDisplayMode(GLUT_RGBA);
  glutInitWindowSize($w,$h);
  my $Window_ID = glutCreateWindow( "OpenGL::Shader test" );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an extensible abstraction for managing OpenGL shaders. As of 1.02 it is included with the OpenGL distribution.</p>
<p>Example usage:</p>

<pre>  # Get a hashref of shader types
  my $shaders = $OpenGL::Shader::GetTypes();
  # Test for shader support
  my $ok = OpenGL::Shader::HasType('Cg');
  # Instantiate a shader - list acceptable shaders by priority
  my $shdr = new OpenGL::Shader('GLSL','ARB');
  # Get shader type and version
  my $type = $shdr-&gt;GetType();
  my $ver = $shdr-&gt;GetVersion();
  # Load shader by strings
  my $stat = $shdr-&gt;Load($fragment,$vertex);
  # Load shader by file
  my $stat = $shdr-&gt;LoadFiles($fragment_file,$vertex_file);
  # Enable
  $shdr-&gt;Enable();
  # Get vertex attribute ID
  # returns undef if not supported or not found
  my $attr_id = $self-&gt;MapAttr($attr_name);
  glVertexAttrib4fARB($attr_id,$x,$y,$z,$w);
  # Get Global Variable ID (uniform/local)
  my $var_id = $self-&gt;Map($var_name);
  # Set float4 vector variable
  $stat = $self-&gt;SetVector($var_name,$x,$y,$z,$w);
  # Set float4x4 matrix via OGA
  $stat = $self-&gt;SetMatrix($var_name,$oga);
  # Do GL rendering
  # Disable
  $shdr-&gt;Disable();
  # Done
  glutDestroyWindow($Window_ID);
</pre> <h2>AUTHOR</h2>
<p>Bob &quot;grafman&quot; Free - grafman@graphcomp.com. Copyright 2007 Graphcomp - ALL RIGHTS RESERVED.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
