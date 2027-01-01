---
title: "ALLEGRO_SHADER_TYPE(3)"
name: "allegro_shader_type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_shader_type/"
description: "ALLEGRO_SHADER_TYPE – Allegro 5 API"
---

<p>ALLEGRO_SHADER_TYPE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef enum ALLEGRO_SHADER_TYPE ALLEGRO_SHADER_TYPE;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Used with al_attach_shader_source(3alleg5) and al_attach_shader_source_file(3alleg5) to specify how to interpret the attached source.</p>
<dl> 
<dt>ALLEGRO_VERTEX_SHADER</dt> 
<dd>A vertex shader is executed for each vertex it is used with. The program will output exactly one vertex at a time.</dd>
</dl> <p>When Allegro’s graphics are being used then in addition to all vertices of primitives from the primitives addon, each drawn bitmap also consists of four vertices.</p> <dl> 
<dt>ALLEGRO_PIXEL_SHADER</dt> 
<dd>A pixel shader is executed for each pixel it is used with. The program will output exactly one pixel at a time - either in the backbuffer or in the current target bitmap.</dd>
</dl> <p>With Allegro’s builtin graphics this means the shader is for example called for each destination pixel of the output of an al_draw_bitmap(3alleg5) call.</p>
<p>A more accurate term for pixel shader would be fragment shader since one final pixel in the target bitmap is not necessarily composed of only a single output but of multiple fragments (for example when multi-sampling is being used).</p> <h2>SINCE</h2>
<p>5.1.0</p>
