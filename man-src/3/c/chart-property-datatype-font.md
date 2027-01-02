---
title: "Chart::Property::DataType::Font(3)"
name: "chart-property-datatype-font"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-property-datatype-font/"
description: "Chart::Font – read only single font holding objects"
---

<p>Chart::Font – read only single font holding objects</p> <h2>SYNOPSIS</h2>
<pre><code>    my $red = Chart::Color-&gt;new('red');
    say $red-&gt;add('blue')-&gt;name;              # magenta, mixed in RGB space
    Chart::Color-&gt;new( 0, 0, 255)-&gt;hsl        # 240, 100, 50 = blue
    $blue-&gt;blend_with({H=&gt; 0, S=&gt; 0, L=&gt; 80}, 0.1);# mix blue with a little grey
    $red-&gt;gradient( '#0000FF', 10);           # 10 colors from red to blue  
    $red-&gt;complementary( 3 );                 # get fitting red green and blue</code></pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2022 Herbert Breunung.</p>
<p>This program is free software; you can redistribute it and/or modify it under same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Herbert Breunung, &lt;lichtkind@cpan.org&gt;</p>
