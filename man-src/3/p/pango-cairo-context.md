---
title: "Pango::Cairo::Context(3)"
name: "pango-cairo-context"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-cairo-context/"
description: "Pango::Cairo::Context – Using Cairo contexts with pango"
---

<p>Pango::Cairo::Context – Using Cairo contexts with pango</p> <h2>HIERARCHY</h2>
<pre>  Glib::Object
  +----Pango::Context
       +----Pango::Cairo::Context
</pre> <h2>METHODS</h2> <h3>fontoptions = Pango::Cairo::Context::get_font_options ($context)</h3>
<dl> 
<dt>•</dt> 
<dd>$context (Pango::Context)</dd>
</dl> <h3>Pango::Cairo::Context::set_font_options ($context, $options)</h3>
<ul> <li>$context (Pango::Context)</li> <li>$options (Cairo::FontOptions)</li>
</ul> <h3>double = Pango::Cairo::Context::get_resolution ($context)</h3>
<dl> 
<dt>•</dt> 
<dd>$context (Pango::Context)</dd>
</dl> <h3>Pango::Cairo::Context::set_resolution ($context, $dpi)</h3>
<ul> <li>$context (Pango::Context)</li> <li>$dpi (double)</li>
</ul> <h3>Pango::Cairo::Context::set_shape_renderer ($context, $func=undef, $data=undef)</h3>
<ul> <li>$context (Pango::Context)</li> <li>$func (scalar)</li> <li>$data (scalar)</li>
</ul>
<p>Since: pango 1.18</p> <h2>SEE ALSO</h2>
<p>Pango</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
