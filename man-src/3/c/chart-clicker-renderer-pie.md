---
title: "Chart::Clicker::Renderer::Pie(3)"
name: "chart-clicker-renderer-pie"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-renderer-pie/"
description: "Chart::Clicker::Renderer::Pie – Pie renderer"
---

<p>Chart::Clicker::Renderer::Pie – Pie renderer</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  my $pier = Chart::Clicker::Renderer::Pie-&gt;new;
  # Optionally set the stroke width
  $pier-&gt;brush-&gt;width(2);</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Renderer::Pie renders a dataset as slices of a pie. The keys of like-named Series are totaled and keys are ignored. So for a dataset like:</p>

<pre>  my $series = Chart::Clicker::Data::Series-&gt;new(
      keys    =&gt; [ 1, 2, 3 ],
      values  =&gt; [ 1, 2, 3],
  );
  my $series2 = Chart::Clicker::Data::Series-&gt;new(
      keys    =&gt; [ 1, 2, 3],
      values  =&gt; [ 1, 1, 1 ],
  );
</pre>
<p>The keys are discarded and a pie chart will be drawn with $series' slice at 66% (1 + 2 + 3 = 6) and $series2's at 33% (1 + 1 + 1 = 3).</p> <h2>ATTRIBUTES</h2> <h3>border_color</h3>
<p>Set/Get the color to use for the border.</p> <h3>brush</h3>
<p>Set/Get a brush to be used for the pie's border.</p> <h3>gradient_color</h3>
<p>If supplied, specifies a color to mix with each slice's color for use as a radial gradient. The best results are usually gotten from mixing with a white or black and manipulating the alpha, like so:</p>

<pre>  $ren-&gt;gradient_color(
    Graphics::Color::RGB-&gt;new(red =&gt; 1, green =&gt; 1, blue =&gt; 1, alpha =&gt; .3)
  );
</pre>
<p>The above will cause each generated color to fade toward a lighter version of itself. Adjust the alpha to increase or decrease the effect.</p> <h3>brush</h3>
<p>Set/Get whether or not the gradient is to be reversed.</p> <h3>starting_angle</h3>
<p>Set/Get a starting angle for the gradient.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
