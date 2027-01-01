---
title: "Pango::LayoutIter(3)"
name: "pango-layoutiter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-layoutiter/"
description: "Pango::LayoutIter – an object used to iterate over the visual extents of a Pango::Layout"
---

<p>Pango::LayoutIter – an object used to iterate over the visual extents of a Pango::Layout</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::LayoutIter
</pre> <h2>METHODS</h2> <h3>boolean = $iter-&gt;<b>at_last_line</b></h3> <h3>integer = $iter-&gt;<b>get_baseline</b></h3> <h3>array reference = $iter-&gt;<b>get_char_extents</b></h3> <h3>list = $iter-&gt;<b>get_cluster_extents</b></h3> <h3>integer = $iter-&gt;<b>get_index</b></h3> <h3>list = $iter-&gt;<b>get_layout_extents</b></h3> <h3>layout = $iter-&gt;<b>get_layout</b></h3>
<p>Since: pango 1.20</p> <h3>list = $iter-&gt;<b>get_line_extents</b></h3> <h3>layoutline = $iter-&gt;<b>get_line</b></h3> <h3>layoutline = $iter-&gt;<b>get_line_readonly</b></h3>
<p>Since: pango 1.16</p> <h3>(y0_, y1_) = $iter-&gt;<b>get_line_yrange</b></h3> <h3>boolean = $iter-&gt;<b>next_char</b></h3> <h3>boolean = $iter-&gt;<b>next_cluster</b></h3> <h3>boolean = $iter-&gt;<b>next_line</b></h3> <h3>boolean = $iter-&gt;<b>next_run</b></h3> <h3>list = $iter-&gt;<b>get_run_extents</b></h3> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
