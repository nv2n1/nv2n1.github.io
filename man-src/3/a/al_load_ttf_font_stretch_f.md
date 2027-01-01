---
title: "al_load_ttf_font_stretch_f(3)"
name: "al_load_ttf_font_stretch_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_load_ttf_font_stretch_f/"
description: "al_load_ttf_font_stretch_f – Allegro 5 API"
---

<p>al_load_ttf_font_stretch_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_ttf.h&gt;
ALLEGRO_FONT *al_load_ttf_font_stretch_f(ALLEGRO_FILE *file,
    char const *filename, int w, int h, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_load_ttf_font_stretch(3alleg5), but the font is read from the file handle. The filename is only used to find possible additional files next to a font file.</p> <p><i>Note:</i> The file handle is owned by the returned ALLEGRO_FONT object and must not be freed by the caller, as FreeType expects to be able to read from it at a later time.</p> <h2>SINCE</h2>
<p>5.0.6, 5.1.0</p> <h2>SEE ALSO</h2>
<p>al_load_ttf_font_stretch(3alleg5)</p>
