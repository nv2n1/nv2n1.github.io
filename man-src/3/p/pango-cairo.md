---
title: "Pango::Cairo(3)"
name: "pango-cairo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-cairo/"
description: "Pango::Cairo – Pango rendering with the Cairo backend"
---

<p>Pango::Cairo – Pango rendering with the Cairo backend</p> <h2>METHODS</h2> <h3>layout = Pango::Cairo::create_layout ($cr)</h3>
<dl> 
<dt>•</dt> 
<dd>$cr (Cairo::Context)</dd>
</dl> <h3>Pango::Cairo::error_underline_path ($cr, $x, $y, $width, $height)</h3>
<ul> <li>$cr (Cairo::Context)</li> <li>$x (double)</li> <li>$y (double)</li> <li>$width (double)</li> <li>$height (double)</li>
</ul>
<p>Since: pango 1.14</p> <h3>Pango::Cairo::glyph_string_path ($cr, $font, $glyphs)</h3>
<ul> <li>$cr (Cairo::Context)</li> <li>$font (Pango::Font)</li> <li>$glyphs (Pango::GlyphString)</li>
</ul> <h3>Pango::Cairo::layout_line_path ($cr, $line)</h3>
<ul> <li>$cr (Cairo::Context)</li> <li>$line (Pango::LayoutLine)</li>
</ul> <h3>Pango::Cairo::layout_path ($cr, $layout)</h3>
<ul> <li>$cr (Cairo::Context)</li> <li>$layout (Pango::Layout)</li>
</ul> <h3>Pango::Cairo::show_error_underline ($cr, $x, $y, $width, $height)</h3>
<ul> <li>$cr (Cairo::Context)</li> <li>$x (double)</li> <li>$y (double)</li> <li>$width (double)</li> <li>$height (double)</li>
</ul>
<p>Since: pango 1.14</p> <h3>Pango::Cairo::show_glyph_string ($cr, $font, $glyphs)</h3>
<ul> <li>$cr (Cairo::Context)</li> <li>$font (Pango::Font)</li> <li>$glyphs (Pango::GlyphString)</li>
</ul> <h3>Pango::Cairo::show_layout ($cr, $layout)</h3>
<ul> <li>$cr (Cairo::Context)</li> <li>$layout (Pango::Layout)</li>
</ul> <h3>Pango::Cairo::show_layout_line ($cr, $line)</h3>
<ul> <li>$cr (Cairo::Context)</li> <li>$line (Pango::LayoutLine)</li>
</ul> <h3>Pango::Cairo::update_context ($cr, $context)</h3>
<ul> <li>$cr (Cairo::Context)</li> <li>$context (Pango::Context)</li>
</ul> <h3>Pango::Cairo::update_layout ($cr, $layout)</h3>
<ul> <li>$cr (Cairo::Context)</li> <li>$layout (Pango::Layout)</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
