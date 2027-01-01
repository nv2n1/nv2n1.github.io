---
title: "ALLEGRO_PRIM_QUALITY(3)"
name: "allegro_prim_quality"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_prim_quality/"
description: "ALLEGRO_PRIM_QUALITY – Allegro 5 API"
---

<p>ALLEGRO_PRIM_QUALITY – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
#define ALLEGRO_PRIM_QUALITY 10
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Controls the quality of the approximation of curved primitives (e.g. circles). Curved primitives are drawn by approximating them with a sequence of line segments. By default, this roughly corresponds to error of less than half of a pixel.</p>
