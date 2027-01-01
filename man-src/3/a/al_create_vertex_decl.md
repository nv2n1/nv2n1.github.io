---
title: "al_create_vertex_decl(3)"
name: "al_create_vertex_decl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_vertex_decl/"
description: "al_create_vertex_decl – Allegro 5 API"
---

<p>al_create_vertex_decl – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
ALLEGRO_VERTEX_DECL* al_create_vertex_decl(const ALLEGRO_VERTEX_ELEMENT* elements, int stride)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates a vertex declaration, which describes a custom vertex format.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>elements - An array of ALLEGRO_VERTEX_ELEMENT(3alleg5) structures.</dd> 
<dt>•</dt> 
<dd>stride - Size of the custom vertex structure</dd>
</dl>
<p><i>Returns:</i> Newly created vertex declaration.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_VERTEX_ELEMENT(3alleg5), ALLEGRO_VERTEX_DECL(3alleg5), al_destroy_vertex_decl(3alleg5)</p>
