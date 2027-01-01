---
title: "Pango::ScriptIter(3)"
name: "pango-scriptiter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-scriptiter/"
description: "Pango::ScriptIter – used to break a string of Unicode into runs by text"
---

<p>Pango::ScriptIter – used to break a string of Unicode into runs by text</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::ScriptIter
</pre> <h2>METHODS</h2> <h3>scriptiter = Pango::ScriptIter-&gt;<b>new</b> ($text)</h3>
<dl> 
<dt>•</dt> 
<dd>$text (string)</dd>
</dl>
<p>Since: pango 1.4</p> <h3>boolean = $iter-&gt;<b>next</b></h3>
<p>Since: pango 1.4</p> <h3>list = $iter-&gt;<b>get_range</b></h3>
<p>Returns the bounds and the script for the region pointed to by <i>$iter</i><i></i>.</p>
<p>Since: pango 1.4</p> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
