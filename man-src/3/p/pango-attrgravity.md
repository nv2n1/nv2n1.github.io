---
title: "Pango::AttrGravity(3)"
name: "pango-attrgravity"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-attrgravity/"
description: "Pango::AttrGravity – Pango gravity attribute"
---

<p>Pango::AttrGravity – Pango gravity attribute</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::AttrGravity
</pre> <h2>METHODS</h2> <h3>attribute = Pango::AttrGravity-&gt;<b>new</b> ($gravity, ...)</h3>
<ul> <li>$gravity (Pango::Gravity)</li> <li>... (list)</li>
</ul>
<p>Since: pango 1.16</p> <h3>gravity = $attr-&gt;<b>value</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list)</dd>
</dl>
<p>Since: pango 1.16</p> <h2>ENUMS AND FLAGS</h2> <h3>enum Pango::Gravity</h3>
<ul> <li>'south' / 'PANGO_GRAVITY_SOUTH'</li> <li>'east' / 'PANGO_GRAVITY_EAST'</li> <li>'north' / 'PANGO_GRAVITY_NORTH'</li> <li>'west' / 'PANGO_GRAVITY_WEST'</li> <li>'auto' / 'PANGO_GRAVITY_AUTO'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
