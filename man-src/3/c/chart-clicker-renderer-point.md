---
title: "Chart::Clicker::Renderer::Point(3)"
name: "chart-clicker-renderer-point"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-renderer-point/"
description: "Chart::Clicker::Renderer::Point – Point renderer"
---

<p>Chart::Clicker::Renderer::Point – Point renderer</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  my $pr = Chart::Clicker::Renderer::Point-&gt;new({
    shape =&gt; Geometry::Primitive::Arc-&gt;new({
        angle1 =&gt; 0,
        angle2 =&gt; 180,
        radius  =&gt; 5
    })
  });</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Renderer::Point renders a dataset as points.</p> <h2>ATTRIBUTES</h2> <h3>shape</h3>
<p>Specify the shape to be used at each point. Defaults to 360 degree arc with a radius of 3.</p> <h3>shape_brush</h3>
<p>Optionally provide a brush with with to stroke each point.</p> <h2>METHODS</h2> <h3>draw_point</h3>
<p>Called for each point. Implemented as a separate method so that subclasses such as Bubble may override the drawing.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
