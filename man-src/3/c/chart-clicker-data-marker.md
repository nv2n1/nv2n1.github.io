---
title: "Chart::Clicker::Data::Marker(3)"
name: "chart-clicker-data-marker"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-data-marker/"
description: "Chart::Clicker::Data::Marker – Highlight arbitrary value(s)"
---

<p>Chart::Clicker::Data::Marker – Highlight arbitrary value(s)</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code> use Chart::Clicker::Data::Marker;
 use Graphics::Color::RGB;
 use Graphics::Primitive::Brush;
 my $cc = Chart::Clicker-&gt;new;
 my $mark = Chart::Clicker::Data::Marker-&gt;new(
    color   =&gt; Graphics::Color::RGB-&gt;new,
    brush  =&gt; Graphics::Primitive::Brush-&gt;new,
    key     =&gt; 12,
    value   =&gt; 123,
    # Optionally
    key2    =&gt; 13,
    value   =&gt; 146
 );
 my $ctx = $cc-&gt;get_context('default');
 $ctx-&gt;add_marker($mark);
 
 $cc-&gt;write_output('foo.png');</code></pre><h2>DESCRIPTION</h2>
<p>Used to highlight a particular key, value or range of either.</p> <h2>ATTRIBUTES</h2> <h3>brush</h3>
<p>Set/Get the brush for this Marker.</p> <h3>color</h3>
<p>Set/Get the color for this marker.</p> <h3>inside_color</h3>
<p>Set/Get the inside color, which will be used if this range has two keys and two values.</p> <h3>key</h3>
<p>Set/Get the key for this marker. This represents a point on the domain.</p> <h3>key2</h3>
<p>Set/Get the key2 for this marker. This represents a second point on the domain and is used to specify a range.</p> <h3>value</h3>
<p>Set/Get the value for this marker. This represents a point on the range.</p> <h3>value2</h3>
<p>Set/Get the value2 for this marker. This represents a second point on the range and is used to specify a range.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
