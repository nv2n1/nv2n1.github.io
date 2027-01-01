---
title: "Glib::Bytes(3)"
name: "glib-bytes"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-bytes/"
description: "Glib::Bytes – Wrappers for bytes objects in GLib"
---

<p>Glib::Bytes – Wrappers for bytes objects in GLib</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Glib::Bytes
</pre> <h2>DESCRIPTION</h2>
<p>In addition to the low-level API documented below, Glib also provides stringification overloading so that you can treat any &quot;Glib::Bytes&quot; object as a normal Perl string.</p> <h2>METHODS</h2> <h3>bytes = Glib::Bytes-&gt;<b>new</b> ($data)</h3>
<dl> 
<dt>•</dt> 
<dd>$data (scalar)</dd>
</dl>
<p>Since: glib 2.32</p> <h3>integer = $bytes1-&gt;<b>compare</b> ($bytes2)</h3>
<dl> 
<dt>•</dt> 
<dd>$bytes2 (Glib::Bytes)</dd>
</dl>
<p>Since: glib 2.32</p> <h3>scalar = $bytes-&gt;<b>get_data</b></h3>
<p>Since: glib 2.32</p> <h3>boolean = $bytes1-&gt;<b>equal</b> ($bytes2)</h3>
<dl> 
<dt>•</dt> 
<dd>$bytes2 (Glib::Bytes)</dd>
</dl>
<p>Since: glib 2.32</p> <h3>integer = $bytes-&gt;<b>hash</b></h3>
<p>Since: glib 2.32</p> <h3>unsigned = $bytes-&gt;<b>get_size</b></h3>
<p>Since: glib 2.32</p> <h2>SEE ALSO</h2>
<p>Glib, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
