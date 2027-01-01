---
title: "al_register_font_loader(3)"
name: "al_register_font_loader"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_register_font_loader/"
description: "al_register_font_loader – Allegro 5 API"
---

<p>al_register_font_loader – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
bool al_register_font_loader(char const *extension,
   ALLEGRO_FONT *(*load_font)(char const *filename, int size, int flags))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Informs Allegro of a new font file type, telling it how to load files of this format.</p>
<p>The extension should include the leading dot (`.') character. It will be matched case-insensitively.</p>
<p>The load_font argument may be NULL to unregister an entry.</p>
<p>Returns true on success, false on error. Returns false if unregistering an entry that doesn’t exist.</p> <h2>SEE ALSO</h2>
<p>al_init_font_addon(3alleg5)</p>
