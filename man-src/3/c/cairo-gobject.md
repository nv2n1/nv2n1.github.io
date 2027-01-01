---
title: "Cairo::GObject(3)"
name: "cairo-gobject"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cairo-gobject/"
description: "Cairo::GObject – Integrate Cairo into the Glib type system"
---

<p>Cairo::GObject – Integrate Cairo into the Glib type system</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cairo::GObject;
  # Cairo and Glib are now loaded and the Cairo types are registered with
  # Glib's type machinery.  This allows you to correctly use Cairo types
  # in signals and properties.</code></pre><h2>ABSTRACT</h2>
<p>Cairo::GObject registers Cairo's types (&quot;Cairo::Context&quot;, &quot;Cairo::Surface&quot;, etc.) with Glib's type systems so that they can be used normally in signals and properties. If you have encountered an error akin to this:</p>

<pre>  GType CairoContext (15497280) is not registered with gperl
</pre>
<p>-- then you need to use Cairo::GObject.</p> <h2>AUTHORS</h2>
<dl> 
<dt>Torsten Schoenfeld &lt;kaffeetisch at gmx dot de&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 by the cairo perl team</p>
