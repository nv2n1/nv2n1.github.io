---
title: "al_get_d3d_device(3)"
name: "al_get_d3d_device"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_d3d_device/"
description: "al_get_d3d_device – Allegro 5 API"
---

<p>al_get_d3d_device – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_direct3d.h&gt;
LPDIRECT3DDEVICE9 al_get_d3d_device(ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the Direct3D device of the display. The return value is undefined if the display was not created with the Direct3D flag.</p>
<p><i>Returns:</i> A pointer to the Direct3D device.</p>
