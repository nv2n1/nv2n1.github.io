---
title: "ALLEGRO_PRIM_TYPE(3)"
name: "allegro_prim_type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_prim_type/"
description: "ALLEGRO_PRIM_TYPE – Allegro 5 API"
---

<p>ALLEGRO_PRIM_TYPE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
typedef enum ALLEGRO_PRIM_TYPE
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Enumerates the types of primitives this addon can draw.</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_PRIM_POINT_LIST - A list of points, each vertex defines a point</dd> 
<dt>•</dt> 
<dd>ALLEGRO_PRIM_LINE_LIST - A list of lines, sequential pairs of vertices define disjointed lines</dd> 
<dt>•</dt> 
<dd>ALLEGRO_PRIM_LINE_STRIP - A strip of lines, sequential vertices define a strip of lines</dd> 
<dt>•</dt> 
<dd>ALLEGRO_PRIM_LINE_LOOP - Like a line strip, except at the end the first and the last vertices are also connected by a line</dd> 
<dt>•</dt> 
<dd>ALLEGRO_PRIM_TRIANGLE_LIST - A list of triangles, sequential triplets of vertices define disjointed triangles</dd> 
<dt>•</dt> 
<dd>ALLEGRO_PRIM_TRIANGLE_STRIP - A strip of triangles, sequential vertices define a strip of triangles</dd> 
<dt>•</dt> 
<dd>ALLEGRO_PRIM_TRIANGLE_FAN - A fan of triangles, all triangles share the first vertex</dd>
</dl>
