---
title: "Pango::Matrix(3)"
name: "pango-matrix"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-matrix/"
description: "Pango::Matrix – A structure specifying a transformation between user-space coordinates and device coordinates"
---

<p>Pango::Matrix – A structure specifying a transformation between user-space coordinates and device coordinates</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::Matrix
</pre> <h2>METHODS</h2> <h3>matrix = Pango::Matrix-&gt;<b>new</b> ($xx=1., $xy=0., $yx=0., $yy=1., $x0=0., $y0=0.)</h3>
<ul> <li>$xx (double)</li> <li>$xy (double)</li> <li>$yx (double)</li> <li>$yy (double)</li> <li>$x0 (double)</li> <li>$y0 (double)</li>
</ul> <h3>$matrix-&gt;<b>concat</b> ($new_matrix)</h3>
<dl> 
<dt>•</dt> 
<dd>$new_matrix (Pango::Matrix)</dd>
</dl> <h3>$matrix-&gt;<b>rotate</b> ($degrees)</h3>
<dl> 
<dt>•</dt> 
<dd>$degrees (double)</dd>
</dl> <h3>$matrix-&gt;<b>scale</b> ($scale_x, $scale_y)</h3>
<ul> <li>$scale_x (double)</li> <li>$scale_y (double)</li>
</ul> <h3>(dx, dy) = $matrix-&gt;<b>transform_distance</b> ($dx, $dy)</h3>
<ul> <li>$dx (double)</li> <li>$dy (double)</li>
</ul>
<p>Since: pango 1.16</p> <h3>array reference = $matrix-&gt;<b>transform_pixel_rectangle</b> ($rect)</h3>
<dl> 
<dt>•</dt> 
<dd>$rect (array reference)</dd>
</dl>
<p>Since: pango 1.16</p> <h3>(x, y) = $matrix-&gt;<b>transform_point</b> ($x, $y)</h3>
<ul> <li>$x (double)</li> <li>$y (double)</li>
</ul>
<p>Since: pango 1.16</p> <h3>array reference = $matrix-&gt;<b>transform_rectangle</b> ($rect)</h3>
<dl> 
<dt>•</dt> 
<dd>$rect (array reference)</dd>
</dl>
<p>Since: pango 1.16</p> <h3>$matrix-&gt;<b>translate</b> ($tx, $ty)</h3>
<ul> <li>$tx (double)</li> <li>$ty (double)</li>
</ul> <h3>double = $matrix-&gt;<b>x0</b> ($new)</h3>
<dl> 
<dt>•</dt> 
<dd>$new (double)</dd>
</dl> <h3>double = $matrix-&gt;<b>xx</b> ($new=0)</h3>
<dl> 
<dt>•</dt> 
<dd>$new (double)</dd>
</dl> <h3>double = $matrix-&gt;<b>xy</b> ($new)</h3>
<dl> 
<dt>•</dt> 
<dd>$new (double)</dd>
</dl> <h3>double = $matrix-&gt;<b>y0</b> ($new)</h3>
<dl> 
<dt>•</dt> 
<dd>$new (double)</dd>
</dl> <h3>double = $matrix-&gt;<b>yx</b> ($new)</h3>
<dl> 
<dt>•</dt> 
<dd>$new (double)</dd>
</dl> <h3>double = $matrix-&gt;<b>yy</b> ($new)</h3>
<dl> 
<dt>•</dt> 
<dd>$new (double)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
