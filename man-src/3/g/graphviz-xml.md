---
title: "GraphViz::XML(3)"
name: "graphviz-xml"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphviz-xml/"
description: "GraphViz::XML – Visualise XML as a tree"
---

<p>GraphViz::XML – Visualise XML as a tree</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphViz::XML;
  my $graph = GraphViz::XML-&gt;new($xml);
  print $g-&gt;as_png;</code></pre><h2>DESCRIPTION</h2>
<p>This module makes it easy to visualise XML as a tree. XML is hard for humans to grasp, especially if the XML is computer-generated. This modules aims to visualise the XML as a graph in order to make the structure of the XML clear and to aid in understanding the XML.</p>
<p>XML elements are represented as diamond nodes, with links to elements within them. Character data is represented in round nodes.</p>
<p>Note that the XML::Twig module should be installed.</p> <h2>METHODS</h2> <h3>new</h3>
<p>This is the constructor. It takes one mandatory argument, which is the XML to be visualised. A GraphViz object is returned.</p>

<pre>  my $graph = GraphViz::XML-&gt;new($xml);
</pre> <h3>as_*</h3>
<p>The XML can be visualised in a number of different graphical formats. Methods include as_ps, as_hpgl, as_pcl, as_mif, as_pic, as_gd, as_gd2, as_gif, as_jpeg, as_png, as_wbmp, as_ismap, as_imap, as_vrml, as_vtx, as_mp, as_fig, as_svg. See the GraphViz documentation for more information. The two most common methods are:</p>

<pre>  # Print out a PNG-format file
  print $g-&gt;as_png;
  # Print out a PostScript-format file
  print $g-&gt;as_ps;
</pre> <h2>BUGS</h2>
<p>GraphViz tends to reorder the nodes. I hope to find a work around soon (possibly with ports).</p> <h2>AUTHOR</h2>
<p>Leon Brocard &lt;<i>acme@astray.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001, Leon Brocard</p>
<p>This module is free software; you can redistribute it or modify it under the Perl License, a copy of which is available at &lt;http://dev.perl.org/licenses/&gt;.</p>
