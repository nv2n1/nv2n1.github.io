---
title: "Chart::Clicker::Renderer(3)"
name: "chart-clicker-renderer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-renderer/"
description: "Chart::Clicker::Renderer – Base class for renderers"
---

<p>Chart::Clicker::Renderer – Base class for renderers</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  my $renderer = Chart::Clicker::Renderer::Foo-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Renderer represents the plot of the chart.</p> <h2>ATTRIBUTES</h2> <h3>additive</h3>
<p>Read-only value that informs Clicker that this renderer uses the combined ranges of all the series it charts in total. Used for 'stacked' renderers like StackedBar, StackedArea and Line (which will stack if told to). Note: If you set a renderer to additive that <b>isn't</b> additive, this will produce wonky results.</p> <h3>context</h3>
<p>The context to which this Renderer is attached.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
