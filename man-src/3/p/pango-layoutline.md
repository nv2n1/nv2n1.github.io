---
title: "Pango::LayoutLine(3)"
name: "pango-layoutline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-layoutline/"
description: "Pango::LayoutLine – a line in a Pango::Layout"
---

<p>Pango::LayoutLine – a line in a Pango::Layout</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::LayoutLine
</pre> <h2>METHODS</h2> <h3>(ink_rect, logical_rect) = $line-&gt;<b>get_extents</b></h3> <h3>(ink_rect, logical_rect) = $line-&gt;<b>get_pixel_extents</b></h3> <h3>x_pos = $line-&gt;<b>index_to_x</b> ($index_, $trailing)</h3>
<ul> <li>$index_ (integer)</li> <li>$trailing (boolean)</li>
</ul> <h3>list = $line-&gt;<b>get_pixel_extents</b></h3> <h3>list = $line-&gt;<b>get_x_ranges</b> ($start_index, $end_index)</h3>
<ul> <li>$start_index (integer)</li> <li>$end_index (integer)</li>
</ul> <h3>list = $line-&gt;<b>x_to_index</b> ($x_pos)</h3>
<dl> 
<dt>•</dt> 
<dd>$x_pos (integer)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
