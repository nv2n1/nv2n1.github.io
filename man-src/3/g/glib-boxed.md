---
title: "Glib::Boxed(3)"
name: "glib-boxed"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-boxed/"
description: "Glib::Boxed – Generic wrappers for C structures"
---

<p>Glib::Boxed – Generic wrappers for C structures</p> <h2>DESCRIPTION</h2>
<p>Glib::Boxed is a generic wrapper mechanism for arbitrary C structures. For the most part you don't care about this as a Perl developer, but it is important to know that all Glib::Boxed descendents can be copied with the &quot;copy&quot; method.</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
</pre> <h2>METHODS</h2> <h3>copy_of_boxed = $boxed-&gt;<b>copy</b></h3>
<p>Create and return a new copy of <i>$boxed</i><i></i>.</p> <h2>SEE ALSO</h2>
<p>Glib</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
