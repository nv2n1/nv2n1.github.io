---
title: "Pango::FontFace(3)"
name: "pango-fontface"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-fontface/"
description: "Pango::FontFace – object for Pango representing a group of fonts varying only in size"
---

<p>Pango::FontFace – object for Pango representing a group of fonts varying only in size</p> <h2>HIERARCHY</h2>
<pre>  Glib::Object
  +----Pango::FontFace
</pre> <h2>METHODS</h2> <h3>fontdescription = $face-&gt;<b>describe</b></h3> <h3>string = $face-&gt;<b>get_face_name</b></h3> <h3>boolean = $face-&gt;<b>is_synthesized</b></h3>
<p>Since: pango 1.18</p> <h3>@sizes = $face-&gt;<b>list_sizes</b></h3>
<p>List the sizes available for a bitmapped font. For scalable fonts, this will return an empty list.</p>
<p>Since: pango 1.4</p> <h2>SEE ALSO</h2>
<p>Pango, Glib::Object</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
