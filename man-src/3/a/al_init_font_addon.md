---
title: "al_init_font_addon(3)"
name: "al_init_font_addon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_init_font_addon/"
description: "al_init_font_addon – Allegro 5 API"
---

<p>al_init_font_addon – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
bool al_init_font_addon(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Initialise the font addon.</p>
<p>Note that if you intend to load bitmap fonts, you will need to initialise allegro_image separately (unless you are using another library to load images).</p>
<p>Similarly, if you wish to load truetype-fonts, do not forget to also call al_init_ttf_addon(3alleg5).</p>
<p>Returns true on success, false on failure. On the 5.0 branch, this function has no return value. You may wish to avoid checking the return value if your code needs to be compatible with Allegro 5.0. Currently, the function will never return false.</p> <h2>SEE ALSO</h2>
<p>al_init_image_addon(3alleg5), al_init_ttf_addon(3alleg5), al_shutdown_font_addon(3alleg5)</p>
