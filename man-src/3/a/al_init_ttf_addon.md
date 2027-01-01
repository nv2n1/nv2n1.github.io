---
title: "al_init_ttf_addon(3)"
name: "al_init_ttf_addon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_init_ttf_addon/"
description: "al_init_ttf_addon – Allegro 5 API"
---

<p>al_init_ttf_addon – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_ttf.h&gt;
bool al_init_ttf_addon(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Call this after al_init_font_addon(3alleg5) to make al_load_font(3alleg5) recognize “.ttf” and other formats supported by al_load_ttf_font(3alleg5).</p>
<p>Returns true on success, false on failure.</p>
