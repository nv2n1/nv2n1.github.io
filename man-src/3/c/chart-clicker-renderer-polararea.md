---
title: "Chart::Clicker::Renderer::PolarArea(3)"
name: "chart-clicker-renderer-polararea"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-renderer-polararea/"
description: "Chart::Clicker::Renderer::PolarArea – Polar Area renderer"
---

<p>Chart::Clicker::Renderer::PolarArea – Polar Area renderer</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  my $par = Chart::Clicker::Renderer::PolarArea-&gt;new;
  # Optionally set the stroke
  $par-&gt;brush-&gt;width(2);
  # and color
  $par-&gt;border_color(Graphics::Color::RGB-&gt;new(red =&gt; 1, green =&gt; 1, blue =&gt; 1));</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Renderer::PolarArea renders each series as a slice of a pie. The values of the series determine the radius of each slice, with larger values making the slices longer. The 360 degrees of pie is divided equally.</p> <h2>ATTRIBUTES</h2> <h3>border_color</h3>
<p>Set/Get the color to use for the border.</p> <h3>brush</h3>
<p>Set/Get a brush to be used for the polar area's borders, which are around each slice.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
