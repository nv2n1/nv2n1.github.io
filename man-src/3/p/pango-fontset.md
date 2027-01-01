---
title: "Pango::Fontset(3)"
name: "pango-fontset"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-fontset/"
description: "Pango::Fontset – object containing a set of Pango::Font objects"
---

<p>Pango::Fontset – object containing a set of Pango::Font objects</p> <h2>HIERARCHY</h2>
<pre>  Glib::Object
  +----Pango::Fontset
</pre> <h2>METHODS</h2> <h3>font = $fontset-&gt;<b>get_font</b> ($wc)</h3>
<dl> 
<dt>•</dt> 
<dd>$wc (integer)</dd>
</dl> <h3>$fontset-&gt;<b>foreach</b> ($func, $data=undef)</h3>
<ul> <li>$func (scalar)</li> <li>$data (scalar)</li>
</ul>
<p>Since: pango 1.4</p> <h3>fontmetrics = $fontset-&gt;<b>get_metrics</b></h3> <h2>SEE ALSO</h2>
<p>Pango, Glib::Object</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
