---
title: "Chart::Clicker::Renderer::Bar(3)"
name: "chart-clicker-renderer-bar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-renderer-bar/"
description: "Chart::Clicker::Renderer::Bar – Bar renderer"
---

<p>Chart::Clicker::Renderer::Bar – Bar renderer</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  my $br = Chart::Clicker::Renderer::Bar-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Renderer::Bar renders a dataset as bars.</p> <h2>NEGATIVE BARS</h2>
<p>If you'd like to render both &quot;negative and positive&quot; bars, look at Chart::Clicker::Axis's &quot;baseline&quot; attribute. Setting it will result in something like this:</p> <h3>bar_padding</h3>
<p>How much padding to put around a bar. A padding of 4 will result in 2 pixels on each side.</p> <h2>ATTRIBUTES</h2> <h3>bar_width</h3>
<p>Allows you to override the calculation that determines the optimal width for bars. Be careful using this as it can making things look terrible. Note that this number is divided evenly between all the values in a series when charting multiple series.</p> <h3>brush</h3>
<p>Set/Get the brush to use around each bar.</p> <h3>opacity</h3>
<p>Set/Get the alpha value to make each bar more or less opaque.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
