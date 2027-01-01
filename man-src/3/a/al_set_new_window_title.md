---
title: "al_set_new_window_title(3)"
name: "al_set_new_window_title"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_new_window_title/"
description: "al_set_new_window_title – Allegro 5 API"
---

<p>al_set_new_window_title – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_new_window_title(const char *title)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the title that will be used when a new display is created. Allegro uses a static buffer of ALLEGRO_NEW_WINDOW_TITLE_MAX_SIZE(3alleg5) to store this, so the length of the titme you set must be less than this.</p> <h2>SEE ALSO</h2>
<p>al_set_window_title(3alleg5), al_get_new_window_title(3alleg5), al_create_display(3alleg5), ALLEGRO_NEW_WINDOW_TITLE_MAX_SIZE(3alleg5)</p> <h2>SINCE</h2>
<p>5.1.12</p>
