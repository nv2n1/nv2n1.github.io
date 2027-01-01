---
title: "Pango::AttrWeight(3)"
name: "pango-attrweight"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-attrweight/"
description: "Pango::AttrWeight – Pango font weight attribute"
---

<p>Pango::AttrWeight – Pango font weight attribute</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::AttrWeight
</pre> <h2>METHODS</h2> <h3>attribute = Pango::AttrWeight-&gt;<b>new</b> ($weight, ...)</h3>
<ul> <li>$weight (Pango::Weight)</li> <li>... (list)</li>
</ul> <h3>weight = $attr-&gt;<b>value</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list)</dd>
</dl> <h2>ENUMS AND FLAGS</h2> <h3>enum Pango::Weight</h3>
<ul> <li>'thin' / 'PANGO_WEIGHT_THIN'</li> <li>'ultralight' / 'PANGO_WEIGHT_ULTRALIGHT'</li> <li>'light' / 'PANGO_WEIGHT_LIGHT'</li> <li>'semilight' / 'PANGO_WEIGHT_SEMILIGHT'</li> <li>'book' / 'PANGO_WEIGHT_BOOK'</li> <li>'normal' / 'PANGO_WEIGHT_NORMAL'</li> <li>'medium' / 'PANGO_WEIGHT_MEDIUM'</li> <li>'semibold' / 'PANGO_WEIGHT_SEMIBOLD'</li> <li>'bold' / 'PANGO_WEIGHT_BOLD'</li> <li>'ultrabold' / 'PANGO_WEIGHT_ULTRABOLD'</li> <li>'heavy' / 'PANGO_WEIGHT_HEAVY'</li> <li>'ultraheavy' / 'PANGO_WEIGHT_ULTRAHEAVY'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
