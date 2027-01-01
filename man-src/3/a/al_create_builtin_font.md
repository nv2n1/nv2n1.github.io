---
title: "al_create_builtin_font(3)"
name: "al_create_builtin_font"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_builtin_font/"
description: "al_create_builtin_font – Allegro 5 API"
---

<p>al_create_builtin_font – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
ALLEGRO_FONT *al_create_builtin_font(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates a monochrome bitmap font (8x8 pixels per character).</p>
<p>This font is primarily intended to be used for displaying information in environments or during early runtime states where no external font data is available or loaded (e.g. for debugging).</p>
<p>The builtin font contains the following unicode character ranges:</p>
<dl> 
 
<dd> <pre>0x0020 to 0x007F (ASCII)
0x00A1 to 0x00FF (Latin 1)
0x0100 to 0x017F (Extended A)
0x20AC to 0x20AC (euro currency symbol)
    </pre> </dd>
</dl>
<p>Returns NULL on an error.</p>
<p>The font memory must be freed the same way as for any other font, using al_destroy_font(3alleg5).</p> <h2>SINCE</h2>
<p>5.0.8, 5.1.3</p> <h2>SEE ALSO</h2>
<p>al_load_bitmap_font(3alleg5), al_destroy_font(3alleg5)</p>
