---
title: "al_x_set_initial_icon(3)"
name: "al_x_set_initial_icon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_x_set_initial_icon/"
description: "al_x_set_initial_icon – Allegro 5 API"
---

<p>al_x_set_initial_icon – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_x.h&gt;
bool al_x_set_initial_icon(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>On some window managers (notably Ubuntu’s Unity) al_set_display_icon doesn’t work and you need to use a .desktop file. But with this function you can set an icon before calling al_create_display. This works by setting the icon before XMapWindow.</p> <h2>SINCE</h2>
<p>5.2.3</p> <p><i>[Unstable API]:</i> New API.</p>
