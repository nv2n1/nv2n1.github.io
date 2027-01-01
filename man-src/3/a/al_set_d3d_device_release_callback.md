---
title: "al_set_d3d_device_release_callback(3)"
name: "al_set_d3d_device_release_callback"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_d3d_device_release_callback/"
description: "al_set_d3d_device_release_callback – Allegro 5 API"
---

<p>al_set_d3d_device_release_callback – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_direct3d.h&gt;
void al_set_d3d_device_release_callback(
   void (*callback)(ALLEGRO_DISPLAY *display))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The callback will be called whenever a D3D device is reset (minimize, toggle fullscreen window, etc). In the callback you should release any d3d resources you have created yourself. The callback receives the affected display as a parameter.</p>
<p>Pass NULL to disable the callback.</p> <h2>SINCE</h2>
<p>5.1.0</p>
