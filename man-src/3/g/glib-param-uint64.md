---
title: "Glib::Param::UInt64(3)"
name: "glib-param-uint64"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-param-uint64/"
description: "Glib::Param::UInt64 – Wrapper for uint64 parameters in GLib"
---

<p>Glib::Param::UInt64 – Wrapper for uint64 parameters in GLib</p> <h2>HIERARCHY</h2>
<pre>  Glib::ParamSpec
  +----Glib::Param::UInt64
</pre> <h2>DESCRIPTION</h2>
<p>This page documents the extra accessors available for the unsigned 64 bit integer type paramspecs. On 32 bit machines and even on some 64 bit machines, perl really only supports 32 bit integers, so all of these methods convert the values to and from Perl strings if necessary.</p> <h2>METHODS</h2> <h3>64 bit unsigned = $pspec-&gt;<b>get_maximum</b></h3> <h3>64 bit unsigned = $pspec-&gt;<b>get_minimum</b></h3> <h2>SEE ALSO</h2>
<p>Glib, Glib::ParamSpec</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
