---
title: "Chart::Clicker::Renderer::Area(3)"
name: "chart-clicker-renderer-area"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-renderer-area/"
description: "Chart::Clicker::Renderer::Area – Area renderer"
---

<p>Chart::Clicker::Renderer::Area – Area renderer</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  my $ar = Chart::Clicker::Renderer::Area-&gt;new({
      fade =&gt; 1,
      brush =&gt; Graphics::Primitive::Brush-&gt;new({
          width =&gt; 2
      })
  });</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Renderer::Area renders a dataset as line-like polygons with their interior areas filled.</p> <h2>ATTRIBUTES</h2> <h3>brush</h3>
<p>Set/Get the brush that informs the line surrounding the area renders individual segments.</p> <h3>fade</h3>
<p>Set/Get the fade flag, which turns on or off a gradient in the area renderer.</p> <h3>opacity</h3>
<p>Set the alpha value for the renderer, which makes things more or less opaque.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
