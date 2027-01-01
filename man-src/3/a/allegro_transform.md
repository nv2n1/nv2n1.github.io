---
title: "ALLEGRO_TRANSFORM(3)"
name: "allegro_transform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_transform/"
description: "ALLEGRO_TRANSFORM – Allegro 5 API"
---

<p>ALLEGRO_TRANSFORM – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_TRANSFORM ALLEGRO_TRANSFORM;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Defines the generic transformation type, a 4x4 matrix. 2D transforms use only a small subsection of this matrix, namely the top left 2x2 matrix, and the right most 2x1 matrix, for a total of 6 values.</p>
<p><i>Fields:</i></p>
<dl> 
<dt>•</dt> 
<dd>m - A 4x4 float matrix</dd>
</dl>
