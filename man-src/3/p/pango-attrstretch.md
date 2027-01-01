---
title: "Pango::AttrStretch(3)"
name: "pango-attrstretch"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-attrstretch/"
description: "Pango::AttrStretch – Pango font stretch attribute"
---

<p>Pango::AttrStretch – Pango font stretch attribute</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::AttrStretch
</pre> <h2>METHODS</h2> <h3>attribute = Pango::AttrStretch-&gt;<b>new</b> ($stretch, ...)</h3>
<ul> <li>$stretch (Pango::Stretch)</li> <li>... (list)</li>
</ul> <h3>stretch = $attr-&gt;<b>value</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list)</dd>
</dl> <h2>ENUMS AND FLAGS</h2> <h3>enum Pango::Stretch</h3>
<ul> <li>'ultra-condensed' / 'PANGO_STRETCH_ULTRA_CONDENSED'</li> <li>'extra-condensed' / 'PANGO_STRETCH_EXTRA_CONDENSED'</li> <li>'condensed' / 'PANGO_STRETCH_CONDENSED'</li> <li>'semi-condensed' / 'PANGO_STRETCH_SEMI_CONDENSED'</li> <li>'normal' / 'PANGO_STRETCH_NORMAL'</li> <li>'semi-expanded' / 'PANGO_STRETCH_SEMI_EXPANDED'</li> <li>'expanded' / 'PANGO_STRETCH_EXPANDED'</li> <li>'extra-expanded' / 'PANGO_STRETCH_EXTRA_EXPANDED'</li> <li>'ultra-expanded' / 'PANGO_STRETCH_ULTRA_EXPANDED'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
