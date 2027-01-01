---
title: "Glib::Param::GType(3)"
name: "glib-param-gtype"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-param-gtype/"
description: "Glib::Param::GType – Wrapper for type parameters in GLib"
---

<p>Glib::Param::GType – Wrapper for type parameters in GLib</p> <h2>HIERARCHY</h2>
<pre>  Glib::ParamSpec
  +----Glib::Param::GType
</pre> <h2>DESCRIPTION</h2>
<p>This object describes a parameter which holds the name of a class known to the GLib type system. The name of the class is considered to be the common ancestor for valid values. To create a param that allows any type name, specify &quot;undef&quot; for the package name. Beware, however, that although we say &quot;any type name&quot;, this actually refers to any type registered with Glib; normal Perl packages will not work.</p> <h2>METHODS</h2> <h3>string or undef = $pspec_gtype-&gt;<b>get_is_a_type</b></h3>
<p>If &quot;undef&quot;, then any class is allowed.</p>
<p>Since: glib 2.10</p> <h2>SEE ALSO</h2>
<p>Glib, Glib::ParamSpec</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
