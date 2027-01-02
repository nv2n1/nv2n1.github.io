---
title: "GraphViz::Small(3)"
name: "graphviz-small"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphviz-small/"
description: "GraphViz::Small – subclass of GraphViz with small nodes"
---

<p>GraphViz::Small – subclass of GraphViz with small nodes</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphViz::Small;
  my $g = GraphViz::Small-&gt;new();
  # methods as for GraphViz</code></pre><h2>DESCRIPTION</h2>
<p>Graphs produced by GraphViz are occasionally huge, making it hard to observe the structure. This subclass simply makes the nodes small and empty, allowing the structure to stand out.</p> <h2>METHODS</h2>
<p>As for GraphViz.</p> <h2>AUTHOR</h2>
<p>Leon Brocard &lt;<i>acme@astray.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-1, Leon Brocard</p>
<p>This module is free software; you can redistribute it or modify it under the Perl License, a copy of which is available at &lt;http://dev.perl.org/licenses/&gt;.</p>
