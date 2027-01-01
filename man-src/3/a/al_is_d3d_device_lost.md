---
title: "al_is_d3d_device_lost(3)"
name: "al_is_d3d_device_lost"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_is_d3d_device_lost/"
description: "al_is_d3d_device_lost – Allegro 5 API"
---

<p>al_is_d3d_device_lost – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_direct3d.h&gt;
bool al_is_d3d_device_lost(ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns a boolean indicating whether or not the Direct3D device belonging to the given display is in a lost state.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>display - The display that the device you wish to check is attached to</dd>
</dl>
