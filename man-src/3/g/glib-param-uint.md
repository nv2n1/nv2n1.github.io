---
title: "Glib::Param::UInt(3)"
name: "glib-param-uint"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-param-uint/"
description: "Glib::Param::UInt – Wrapper for uint parameters in GLib"
---

<p>Glib::Param::UInt – Wrapper for uint parameters in GLib</p> <h2>HIERARCHY</h2>
<pre>  Glib::ParamSpec
  +----Glib::Param::UInt
</pre>

<pre>  Glib::ParamSpec
  +----Glib::Param::UChar
  Glib::ParamSpec
  +----Glib::Param::ULong
</pre> <h2>DESCRIPTION</h2>
<p>This page documents the extra accessors available for all of the unsigned integer type paramspecs: UChar, UInt, and ULong. Perl really only supports full-size integers, so all of these methods return UVs; the distinction of integer size is important to the underlying C library and also determines the data value range.</p> <h2>METHODS</h2> <h3>unsigned = $pspec-&gt;<b>get_maximum</b></h3> <h3>unsigned = $pspec-&gt;<b>get_minimum</b></h3> <h2>SEE ALSO</h2>
<p>Glib, Glib::ParamSpec, Glib::ParamSpec</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
