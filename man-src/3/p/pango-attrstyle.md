---
title: "Pango::AttrStyle(3)"
name: "pango-attrstyle"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-attrstyle/"
description: "Pango::AttrStyle – Pango font slant style attribute"
---

<p>Pango::AttrStyle – Pango font slant style attribute</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::AttrStyle
</pre> <h2>METHODS</h2> <h3>attribute = Pango::AttrStyle-&gt;<b>new</b> ($style, ...)</h3>
<ul> <li>$style (Pango::Style)</li> <li>... (list)</li>
</ul> <h3>style = $attr-&gt;<b>value</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list)</dd>
</dl> <h2>ENUMS AND FLAGS</h2> <h3>enum Pango::Style</h3>
<ul> <li>'normal' / 'PANGO_STYLE_NORMAL'</li> <li>'oblique' / 'PANGO_STYLE_OBLIQUE'</li> <li>'italic' / 'PANGO_STYLE_ITALIC'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
