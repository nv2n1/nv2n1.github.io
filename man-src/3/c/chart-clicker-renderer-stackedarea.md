---
title: "Chart::Clicker::Renderer::StackedArea(3)"
name: "chart-clicker-renderer-stackedarea"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-renderer-stackedarea/"
description: "Chart::Clicker::Renderer::StackedArea – Stacked Area renderer"
---

<p>Chart::Clicker::Renderer::StackedArea – Stacked Area renderer</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  my $ar = Chart::Clicker::Renderer::StackedArea-&gt;new({
      fade =&gt; 1,
      brush =&gt; Graphics::Primitive::Brush-&gt;new({
          width =&gt; 2
      })
  });</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Renderer::StackedArea renders a dataset as line-like polygons stacked atop one another.</p> <h2>NOTES</h2>
<p>Note that series with varying keys (e.g. Series 1 has keys 1, 2, 3 but Series 2 only has 1 and 3) will cause you some problems. Since the keys don't match up, neither will the accumulation of area. This may be addressed in the future.</p> <h2>ATTRIBUTES</h2> <h3>brush</h3>
<p>Set/Get the brush that informs the line surrounding the area renders individual segments.</p> <h3>fade</h3>
<p>Set/Get the fade flag, which turns on or off a gradient in the area renderer.</p> <h3>opacity</h3>
<p>Set the alpha value for the renderer, which makes things more or less opaque.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
