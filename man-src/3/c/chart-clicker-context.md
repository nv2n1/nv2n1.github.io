---
title: "Chart::Clicker::Context(3)"
name: "chart-clicker-context"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-context/"
description: "Chart::Clicker::Context – A rendering context: Axes, Markers and a Renderer"
---

<p>Chart::Clicker::Context – A rendering context: Axes, Markers and a Renderer</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  my $clicker = Chart::Clicker-&gt;new;
  my $context = Chart::Clicker::Context-&gt;new(
    name =&gt; 'Foo'
  );
  $clicker-&gt;add_to_contexts('foo', $context);</code></pre><h2>DESCRIPTION</h2>
<p>Contexts represent the way a dataset should be charted. Multiple contexts allow a chart with multiple renderers and axes. See the CONTEXTS section in Chart::Clicker.</p> <h3>renderer</h3>
<p>Set/get this context's renderer</p> <h2>ATTRIBUTES</h2> <h3>domain_axis</h3>
<p>Set/get this context's domain Axis.</p> <h3>markers</h3>
<p>An arrayref of Chart::Clicker::Data::Markers for this context.</p> <h3>name</h3>
<p>Set/get this context's name</p> <h3>range_axis</h3>
<p>Set/get this context's range Axis.</p> <h2>METHODS</h2> <h3>add_marker</h3>
<p>Add a marker to this context.</p> <h3>marker_count</h3>
<p>Get a count of markers in this context.</p> <h3>share_axes_with ($other_context)</h3>
<p>Sets this context's axes to those of the supplied context. This is a convenience method for quickly sharing axes. It's simple doing:</p>

<pre>  $self-&gt;range_axis($other_context-&gt;range_axis);
  $self-&gt;domain_axis($other_context-&gt;domain_axis);
</pre> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
