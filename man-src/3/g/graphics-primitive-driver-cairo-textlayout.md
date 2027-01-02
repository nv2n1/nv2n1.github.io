---
title: "Graphics::Primitive::Driver::Cairo::TextLayout(3)"
name: "graphics-primitive-driver-cairo-textlayout"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-driver-cairo-textlayout/"
description: "Graphics::Primitive::Driver::Cairo::TextLayout – Text layout engine"
---

<p>Graphics::Primitive::Driver::Cairo::TextLayout – Text layout engine</p> <h2>VERSION</h2>
<p>version 0.47</p> <h2>SYNOPSIS</h2>
<pre><code>    my $driver = Graphics::Primitive::Driver::Cairo-&gt;new(format =&gt; 'PDF');
    my $comp = Graphics::Primitive::TextBox-&gt;new;
    my $tl = $driver-&gt;get_textbox_layout($comp);</code></pre><h2>DESCRIPTION</h2>
<p>Implements Graphics::Primitive::Driver::TextLayout. Please refer to it's documentation for usage.</p> <h2>IMPLEMENTATION</h2>
<p>This text layout engine uses Text::Flow and Cairo's &quot;toy text&quot; API to layout text.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cold Hard Code, LLC.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
