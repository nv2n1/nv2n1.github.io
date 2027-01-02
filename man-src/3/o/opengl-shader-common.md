---
title: "OpenGL::Shader::Common(3)"
name: "opengl-shader-common"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opengl-shader-common/"
description: "OpenGL::Shader::Common – base class for use with OpenGL::Shader"
---

<p>OpenGL::Shader::Common – base class for use with OpenGL::Shader</p> <h2>SYNOPSIS</h2>
<pre><code>  # Instantiate a shader
  use OpenGL::Shader;
  my $shdr = new OpenGL::Shader();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a base class for OpenGL shader types. Example usage:</p>

<pre>  use OpenGL::Shader;
  my $shdr = new OpenGL::Shader();
  ##########
  # Methods defined in this module:
  # Get shader type.
  my $type = $shdr-&gt;GetType();
  # Get shader version
  my $ver = $shdr-&gt;GetVersion();
  # Get shader description
  my $desc = $shdr-&gt;GetDescription();
  # Load shader files.
  my $stat = $shdr-&gt;LoadFiles($fragment_file,$vertex_file);
  # Get shader GL constants.
  my $fragment_const = $shdr-&gt;GetFragmentConstant();
  my $vertex_const = $shdr-&gt;GetVertexConstant();
  # Get objects.
  my $fragment_shader = $shdr-&gt;GetFragmentShader();
  my $vertex_shader = $shdr-&gt;GetVertexShader();
  my $program = $shdr-&gt;GetProgram();
  ##########
  # Methods defined in subclasses:
  # Load shader text.
  $shdr-&gt;Load($fragment,$vertex);
  # Enable shader.
  $shdr-&gt;Enable();
  # Set Vertex Attribute
  my $attr_id = $self-&gt;MapAttr($attr_name);
  glVertexAttrib4fARB($attr_id,$x,$y,$z,$w);
  # Get Global Variable ID (uniform/env)
  my $var_id = $self-&gt;Map($var_name);
  # Set float4 vector variable
  $stat = $self-&gt;SetVector($var_name,$x,$y,$z,$w);
  # Set float4x4 matrix via OGA
  $stat = $self-&gt;SetMatrix($var_name,$oga);
  # Disable shader.
  $shdr-&gt;Disable();
  # Destructor.
  $shdr-&gt;DESTROY();
</pre> <h2>AUTHOR</h2>
<p>Bob &quot;grafman&quot; Free - grafman@graphcomp.com. Copyright 2007 Graphcomp - ALL RIGHTS RESERVED</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
