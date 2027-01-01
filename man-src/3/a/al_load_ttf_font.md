---
title: "al_load_ttf_font(3)"
name: "al_load_ttf_font"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_load_ttf_font/"
description: "al_load_ttf_font – Allegro 5 API"
---

<p>al_load_ttf_font – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_ttf.h&gt;
ALLEGRO_FONT *al_load_ttf_font(char const *filename, int size, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Loads a TrueType font from a file using the FreeType library. Quoting from the FreeType FAQ this means support for many different font formats:</p>
<p><i>TrueType, OpenType, Type1, CID, CFF, Windows FON/FNT, X11 PCF, and</i> <i>others</i></p>
<p>The size parameter determines the size the font will be rendered at, specified in pixels. The standard font size is measured in <i>units per EM</i>, if you instead want to specify the size as the total height of glyphs in pixels, pass it as a negative value.</p> <p><i>Note:</i> If you want to display text at multiple sizes, load the font multiple times with different size parameters.</p> <p>The following flags are supported:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_TTF_NO_KERNING - Do not use any kerning even if the font file supports it.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_TTF_MONOCHROME - Load as a monochrome font (which means no anti-aliasing of the font is done).</dd> 
<dt>•</dt> 
<dd>ALLEGRO_TTF_NO_AUTOHINT - Disable the Auto Hinter which is enabled by default in newer versions of FreeType. Since: 5.0.6, 5.1.2</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_init_ttf_addon(3alleg5), al_load_ttf_font_f(3alleg5)</p>
