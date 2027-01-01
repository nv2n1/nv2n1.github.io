---
title: "Pango::FontMap(3)"
name: "pango-fontmap"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-fontmap/"
description: "Pango::FontMap – an object that represents the set of fonts available for a particular rendering system"
---

<p>Pango::FontMap – an object that represents the set of fonts available for a particular rendering system</p> <h2>HIERARCHY</h2>
<pre>  Glib::Object
  +----Pango::FontMap
</pre> <h2>INTERFACES</h2>
<pre>  Glib::Object::_Unregistered::GListModel
</pre> <h2>METHODS</h2> <h3>list = $fontmap-&gt;<b>list_families</b></h3> <h3>font or undef = $fontmap-&gt;<b>load_font</b> ($context, $desc)</h3>
<ul> <li>$context (Pango::Context)</li> <li>$desc (Pango::FontDescription)</li>
</ul> <h3>fontset or undef = $fontmap-&gt;<b>load_fontset</b> ($context, $desc, $language)</h3>
<ul> <li>$context (Pango::Context)</li> <li>$desc (Pango::FontDescription)</li> <li>$language (Pango::Language)</li>
</ul> <h2>PROPERTIES</h2>
<dl> 
<dt>'item-type' (Glib::GType : default &quot;Glib::Object&quot; : readable / private / static-nick / static-blurb)</dt> 
 
<dt>'n-items' (Glib::UInt : default 0 : readable / private / static-nick / static-blurb)</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Pango, Glib::Object</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
