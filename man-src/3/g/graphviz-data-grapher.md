---
title: "GraphViz::Data::Grapher(3)"
name: "graphviz-data-grapher"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphviz-data-grapher/"
description: "GraphViz::Data::Grapher – Visualise data structures as a graph"
---

<p>GraphViz::Data::Grapher – Visualise data structures as a graph</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphViz::Data::Grapher;
  my $graph = GraphViz::Data::Grapher-&gt;new($structure);
  print $graph-&gt;as_png;</code></pre><h2>DESCRIPTION</h2>
<p>This module makes it easy to visualise Perl data structures. Data structures can grow quite large and it can be hard to understand the quite how the structure fits together.</p>
<p>Data::Dumper can help by representing the structure as a text hierarchy, but GraphViz::Data::Grapher goes a step further and visualises the structure by drawing a graph which represents the data structure.</p>
<p>Arrays are represented by records. Scalars are represented by themselves. Array references are represented by a '@' symbol, which is linked to the array. Hash references are represented by a '%' symbol, which is linked to an array of keys, which each link to their value. Object references are represented by 'Object', which then links to the type of the object. Undef is represented by 'undef'.</p> <h2>METHODS</h2> <h3>new</h3>
<p>This is the constructor. It takes a list, which is the data structure to be visualised. A GraphViz object is returned.</p>

<pre>  my $graph = GraphViz::Data::Grapher-&gt;new([3, 4, 5], &quot;Hello&quot;);
</pre> <h3>as_*</h3>
<p>The data structure can be visualised in a number of different graphical formats. Methods include as_ps, as_hpgl, as_pcl, as_mif, as_pic, as_gd, as_gd2, as_gif, as_jpeg, as_png, as_wbmp, as_ismap, as_imap, as_vrml, as_vtx, as_mp, as_fig, as_svg. See the GraphViz documentation for more information. The two most common methods are:</p>

<pre>  # Print out a PNG-format file
  print $graph-&gt;as_png;
  # Print out a PostScript-format file
  print $graph-&gt;as_ps;
</pre> <h2>AUTHOR</h2>
<p>Leon Brocard &lt;<i>acme@astray.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-1, Leon Brocard</p>
<p>This module is free software; you can redistribute it or modify it under the Perl License, a copy of which is available at &lt;http://dev.perl.org/licenses/&gt;.</p>
