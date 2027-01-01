---
title: "Glib::VariantDict(3)"
name: "glib-variantdict"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-variantdict/"
description: "Glib::VariantDict – Utilities for dealing with the GVariantDict mutable interface to GVariant dictionaries"
---

<p>Glib::VariantDict – Utilities for dealing with the GVariantDict mutable interface to GVariant dictionaries</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Glib::VariantDict
</pre> <h2>METHODS</h2> <h3>variantdict = Glib::VariantDict-&gt;<b>new</b> ($from_asv)</h3>
<dl> 
<dt>•</dt> 
<dd>$from_asv (Glib::Variant)</dd>
</dl>
<p>Since: glib 2.40</p> <h3>boolean = $dict-&gt;<b>contains</b> ($key)</h3>
<dl> 
<dt>•</dt> 
<dd>$key (string)</dd>
</dl>
<p>Since: glib 2.40</p> <h3>variant = $dict-&gt;<b>end</b></h3>
<p>Since: glib 2.40</p> <h3>$dict-&gt;<b>insert_value</b> ($key, $value)</h3>
<ul> <li>$key (string)</li> <li>$value (Glib::Variant)</li>
</ul>
<p>Since: glib 2.40</p> <h3>variant = $dict-&gt;<b>lookup_value</b> ($key, $expected_type)</h3>
<ul> <li>$key (string)</li> <li>$expected_type (Glib::VariantType)</li>
</ul>
<p>Since: glib 2.40</p> <h3>boolean = $dict-&gt;<b>remove</b> ($key)</h3>
<dl> 
<dt>•</dt> 
<dd>$key (string)</dd>
</dl>
<p>Since: glib 2.40</p> <h2>SEE ALSO</h2>
<p>Glib, Glib::Boxed, Glib::Variant</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
