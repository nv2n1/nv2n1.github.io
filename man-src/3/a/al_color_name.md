---
title: "al_color_name(3)"
name: "al_color_name"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_name/"
description: "al_color_name – Allegro 5 API"
---

<p>al_color_name – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
ALLEGRO_COLOR al_color_name(char const *name)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return an ALLEGRO_COLOR(3alleg5) with the given name. If the color is not found then black is returned.</p>
<p>See al_color_name_to_rgb(3alleg5) for the list of names.</p>
