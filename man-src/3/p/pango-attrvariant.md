---
title: "Pango::AttrVariant(3)"
name: "pango-attrvariant"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-attrvariant/"
description: "Pango::AttrVariant – Pango font variant attribute"
---

<p>Pango::AttrVariant – Pango font variant attribute</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::AttrVariant
</pre> <h2>METHODS</h2> <h3>attribute = Pango::AttrVariant-&gt;<b>new</b> ($variant, ...)</h3>
<ul> <li>$variant (Pango::Variant)</li> <li>... (list)</li>
</ul> <h3>variant = $attr-&gt;<b>value</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list)</dd>
</dl> <h2>ENUMS AND FLAGS</h2> <h3>enum Pango::Variant</h3>
<ul> <li>'normal' / 'PANGO_VARIANT_NORMAL'</li> <li>'small-caps' / 'PANGO_VARIANT_SMALL_CAPS'</li> <li>'all-small-caps' / 'PANGO_VARIANT_ALL_SMALL_CAPS'</li> <li>'petite-caps' / 'PANGO_VARIANT_PETITE_CAPS'</li> <li>'all-petite-caps' / 'PANGO_VARIANT_ALL_PETITE_CAPS'</li> <li>'unicase' / 'PANGO_VARIANT_UNICASE'</li> <li>'title-caps' / 'PANGO_VARIANT_TITLE_CAPS'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
