---
title: "Chart::Clicker::Renderer::Line(3)"
name: "chart-clicker-renderer-line"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-renderer-line/"
description: "Chart::Clicker::Renderer::Line – Line renderer"
---

<p>Chart::Clicker::Renderer::Line – Line renderer</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  my $lr = Chart::Clicker::Renderer::Line-&gt;new(
    brush =&gt; Graphics::Primitive::Brush-&gt;new({
      #...
    })
  );</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Renderer::Line renders a dataset as lines.</p> <h2>ATTRIBUTES</h2> <h3>additive</h3>
<p>If true, the lines are drawn &quot;stacked&quot;, each key accumulates based on those drawn below it.</p> <h3>brush</h3>
<p>Set/Get a brush to be used for the lines.</p> <h3>shape</h3>
<p>Set a shape object to draw at each of the data points. Adding a shape results in:</p> <h3>shape_brush</h3>
<p>Set/Get the brush to be used on the shapes at each point. If no shape_brush is provided, then the shapes will be filled. The brush allows you to draw a &quot;halo&quot; around each shape. This sometimes help to separate the points from the lines and make them more distinct.</p> <h2>METHODS</h2> <h3>draw_point</h3>
<p>Called for each point encountered on the line.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
