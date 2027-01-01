---
title: "Pango::FontFamily(3)"
name: "pango-fontfamily"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-fontfamily/"
description: "Pango::FontFamily – Pango object representing a family of related font faces"
---

<p>Pango::FontFamily – Pango object representing a family of related font faces</p> <h2>HIERARCHY</h2>
<pre>  Glib::Object
  +----Pango::FontFamily
</pre> <h2>INTERFACES</h2>
<pre>  Glib::Object::_Unregistered::GListModel
</pre> <h2>METHODS</h2> <h3>boolean = $family-&gt;<b>is_monospace</b></h3>
<p>Since: pango 1.4</p> <h3>list = $family-&gt;<b>list_faces</b></h3> <h3>string = $family-&gt;<b>get_name</b></h3> <h2>PROPERTIES</h2>
<dl> 
<dt>'is-monospace' (boolean : default false : readable / private / static-nick / static-blurb)</dt> 
 
<dt>'is-variable' (boolean : default false : readable / private / static-nick / static-blurb)</dt> 
 
<dt>'item-type' (Glib::GType : default &quot;Glib::Object&quot; : readable / private / static-nick / static-blurb)</dt> 
 
<dt>'n-items' (Glib::UInt : default 0 : readable / private / static-nick / static-blurb)</dt> 
 
<dt>'name' (string : default undef : readable / private / static-nick / static-blurb)</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Pango, Glib::Object</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
