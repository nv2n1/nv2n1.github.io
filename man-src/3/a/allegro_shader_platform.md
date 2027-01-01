---
title: "ALLEGRO_SHADER_PLATFORM(3)"
name: "allegro_shader_platform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_shader_platform/"
description: "ALLEGRO_SHADER_PLATFORM – Allegro 5 API"
---

<p>ALLEGRO_SHADER_PLATFORM – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef enum ALLEGRO_SHADER_PLATFORM ALLEGRO_SHADER_PLATFORM;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The underlying platform which the ALLEGRO_SHADER(3alleg5) is built on top of, which dictates the language used to program the shader.</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_AUTO - Pick a platform automatically given the current display flags.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_GLSL - OpenGL Shading Language</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_HLSL - High Level Shader Language (for Direct3D)</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_AUTO_MINIMAL - Like ALLEGRO_SHADER_AUTO, but pick a more minimal implementation that may not support alpha testing.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_GLSL_MINIMAL - Minimal GLSL shader.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_HLSL_MINIMAL - Minimal HLSL shader.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SHADER_HLSL_SM_3_0 - HLSL shader using shader model 3_0.</dd>
</dl> <h2>SINCE</h2>
<p>5.1.0</p>
