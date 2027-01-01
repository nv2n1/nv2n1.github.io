---
title: "al_get_new_bitmap_depth(3)"
name: "al_get_new_bitmap_depth"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_new_bitmap_depth/"
description: "al_get_new_bitmap_depth – Allegro 5 API"
---

<p>al_get_new_bitmap_depth – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_new_bitmap_depth(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the value currently set with al_set_new_bitmap_depth(3alleg5) on the current thread or 0 if none was set.</p> <h2>SINCE</h2>
<p>5.2.1</p> <p><i>[Unstable API]:</i> This is an experimental feature and currently only works for the OpenGL backend.</p>
