---
title: "Pango::AttrUnderline(3)"
name: "pango-attrunderline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-attrunderline/"
description: "Pango::AttrUnderline – Pango underline style attribute"
---

<p>Pango::AttrUnderline – Pango underline style attribute</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::AttrUnderline
</pre> <h2>METHODS</h2> <h3>attribute = Pango::AttrUnderline-&gt;<b>new</b> ($underline, ...)</h3>
<ul> <li>$underline (Pango::Underline)</li> <li>... (list)</li>
</ul> <h3>underline = $attr-&gt;<b>value</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list)</dd>
</dl> <h2>ENUMS AND FLAGS</h2> <h3>enum Pango::Underline</h3>
<ul> <li>'none' / 'PANGO_UNDERLINE_NONE'</li> <li>'single' / 'PANGO_UNDERLINE_SINGLE'</li> <li>'double' / 'PANGO_UNDERLINE_DOUBLE'</li> <li>'low' / 'PANGO_UNDERLINE_LOW'</li> <li>'error' / 'PANGO_UNDERLINE_ERROR'</li> <li>'single-line' / 'PANGO_UNDERLINE_SINGLE_LINE'</li> <li>'double-line' / 'PANGO_UNDERLINE_DOUBLE_LINE'</li> <li>'error-line' / 'PANGO_UNDERLINE_ERROR_LINE'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
