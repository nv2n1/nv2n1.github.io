---
title: "Pango::AttrLanguage(3)"
name: "pango-attrlanguage"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-attrlanguage/"
description: "Pango::AttrLanguage – used to represent attributes that are languages"
---

<p>Pango::AttrLanguage – used to represent attributes that are languages</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::AttrLanguage
</pre> <h2>METHODS</h2> <h3>attribute = Pango::AttrLanguage-&gt;<b>new</b> ($language, ...)</h3>
<ul> <li>$language (Pango::Language)</li> <li>... (list)</li>
</ul>
<p>&quot;Pango::AttrLanguage&quot; doesn't take a reference and doesn't copy the &quot;Pango::Language&quot; object, but demands its validity nonetheless. So make sure the language object stays alive at least as long as the attribute.</p> <h3>language = $attr-&gt;<b>value</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
