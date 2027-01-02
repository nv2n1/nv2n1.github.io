---
title: "Chart::Clicker::Renderer::Bubble(3)"
name: "chart-clicker-renderer-bubble"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-renderer-bubble/"
description: "Chart::Clicker::Renderer::Bubble – Bubble render"
---

<p>Chart::Clicker::Renderer::Bubble – Bubble render</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  my $pr = Chart::Clicker::Renderer::Bubble-&gt;new({
    shape =&gt; Geometry::Primitive::Circle-&gt;new({
        radius =&gt; 3
    })
  });</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Renderer::Bubble is a subclass of the Point renderer where the points' radiuses are determined by the size value of a Series::Size.</p>
<p>Note: <b>This renderer requires you to use a</b> <b>Chart::Clicker::Data::Series::Size</b>.</p> <h2>METHODS</h2> <h3>draw_point</h3>
<p>Called for each point. Implemented as a separate method so that subclasses such as Bubble may override the drawing.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
