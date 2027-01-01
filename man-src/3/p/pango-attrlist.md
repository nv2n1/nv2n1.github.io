---
title: "Pango::AttrList(3)"
name: "pango-attrlist"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-attrlist/"
description: "Pango::AttrList – holds attributes that apply to a section of text"
---

<p>Pango::AttrList – holds attributes that apply to a section of text</p> <h2>DESCRIPTION</h2>
<p>Pango::AttrList is a collection of Pango::Attributes. These attributes annotate text with styles.</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::AttrList
</pre> <h2>METHODS</h2> <h3>attrlist = Pango::AttrList-&gt;<b>new</b></h3> <h3>$list-&gt;<b>change</b> ($attr)</h3>
<dl> 
<dt>•</dt> 
<dd>$attr (Pango::Attribute)</dd>
</dl> <h3>attrlist or undef = $list-&gt;<b>filter</b> ($func, $data=undef)</h3>
<ul> <li>$func (scalar)</li> <li>$data (scalar)</li>
</ul>
<p>Since: pango 1.2</p> <h3>$list-&gt;<b>insert</b> ($attr)</h3>
<dl> 
<dt>•</dt> 
<dd>$attr (Pango::Attribute)</dd>
</dl> <h3>$list-&gt;<b>insert_before</b> ($attr)</h3>
<dl> 
<dt>•</dt> 
<dd>$attr (Pango::Attribute)</dd>
</dl> <h3>attriterator = $list-&gt;<b>get_iterator</b></h3> <h3>($attr_list, $text, $accel_char) = Pango-&gt;<b>parse_markup</b> ($markup_text, $accel_marker)</h3>
<ul> <li>$markup_text (string)</li> <li>$accel_marker (character)</li>
</ul>
<p>Parses marked-up text to create a plaintext string and an attribute list.</p>
<p>If <i>$accel_marker</i><i></i> is supplied and nonzero, the given character will mark the character following it as an accelerator. For example, the accel marker might be an ampersand or underscore. All characters marked as an acclerator will receive a PANGO_UNDERLINE_LOW attribute, and the first character so marked will be returned in <i></i><i>$accel_char</i><i></i>. Two <i></i><i>$accel_marker</i><i></i> characters following each other reduce to a single literal <i></i><i>$accel_marker</i><i></i> character.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$list-&gt;<b>splice</b> ($other, $pos, $len)</h3>
<ul> <li>$other (Pango::AttrList)</li> <li>$pos (integer)</li> <li>$len (integer)</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
