---
title: "Glib::Param::Int(3)"
name: "glib-param-int"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-param-int/"
description: "Glib::Param::Int – Paramspecs for integer types"
---

<p>Glib::Param::Int – Paramspecs for integer types</p> <h2>HIERARCHY</h2>
<pre>  Glib::ParamSpec
  +----Glib::Param::Int
</pre>

<pre>  Glib::ParamSpec
  +----Glib::Param::Char
  Glib::ParamSpec
  +----Glib::Param::Long
</pre> <h2>DESCRIPTION</h2>
<p>This page documents the extra accessors available for all of the integer type paramspecs: Char, Int, and Long. Perl really only supports full-size integers, so all of these methods return IVs; the distinction of integer size is important to the underlying C library and also determines the data value range.</p> <h2>METHODS</h2> <h3>integer = $pspec-&gt;<b>get_maximum</b></h3> <h3>integer = $pspec-&gt;<b>get_minimum</b></h3> <h2>SEE ALSO</h2>
<p>Glib, Glib::ParamSpec, Glib::ParamSpec</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
