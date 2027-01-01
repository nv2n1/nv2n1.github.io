---
title: "Glib::Param::Double(3)"
name: "glib-param-double"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-param-double/"
description: "Glib::Param::Double – Wrapper for double parameters in GLib"
---

<p>Glib::Param::Double – Wrapper for double parameters in GLib</p> <h2>HIERARCHY</h2>
<pre>  Glib::ParamSpec
  +----Glib::Param::Double
</pre>

<pre>  Glib::ParamSpec
  +----Glib::Param::Float
</pre> <h2>DESCRIPTION</h2>
<p>This page documents the extra accessors available for both of the floating-point type paramspecs: Float and Double. Perl really only supports doubles, so all of these methods return NVs (that is, the C type &quot;double&quot;); the distinction of size is important to the underlying C library and also determines the data value range.</p> <h2>SEE ALSO</h2>
<p>Glib, Glib::ParamSpec</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
