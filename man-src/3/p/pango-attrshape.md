---
title: "Pango::AttrShape(3)"
name: "pango-attrshape"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-attrshape/"
description: "Pango::AttrShape – Pango shape attribute"
---

<p>Pango::AttrShape – Pango shape attribute</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::AttrShape
</pre> <h2>METHODS</h2> <h3>attribute = Pango::AttrShape-&gt;<b>new</b> ($ink_rect, $logical_rect, ...)</h3>
<ul> <li>$ink_rect (array reference)</li> <li>$logical_rect (array reference)</li> <li>... (list)</li>
</ul> <h3>array reference = $attr-&gt;<b>ink_rect</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list)</dd>
</dl> <h3>array reference = $attr-&gt;<b>logical_rect</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
