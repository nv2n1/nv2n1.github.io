---
title: "ALLEGRO_SHADER(3)"
name: "allegro_shader"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_shader/"
description: "ALLEGRO_SHADER – Allegro 5 API"
---

<p>ALLEGRO_SHADER – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_SHADER ALLEGRO_SHADER;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>An ALLEGRO_SHADER(3alleg5) is a program that runs on the GPU. It combines both a vertex and a pixel shader. (In OpenGL terms, an ALLEGRO_SHADER(3alleg5) is actually a <i>program</i> which has one or more <i>shaders</i> attached. This can be confusing.)</p>
<p>The source code for the underlying vertex or pixel shader can be provided either as GLSL or HLSL, depending on the value of ALLEGRO_SHADER_PLATFORM(3alleg5) used when creating it.</p> <h2>SINCE</h2>
<p>5.1.0</p>
