---
title: "Graphics::Color::CMYK(3)"
name: "graphics-color-cmyk"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-color-cmyk/"
description: "Graphics::Color::CMYK – CMYK color model"
---

<p>Graphics::Color::CMYK – CMYK color model</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graphics::Color::CMYK;
    my $color = Graphics::Color::CMYK-&gt;new({
        cyan    =&gt; 120,
        magenta =&gt; .5,
        yellow  =&gt; .25,
        key     =&gt; .5
    });</code></pre><h2>DESCRIPTION</h2>
<p>Graphics::Color::CMYK represents a Color in CMYK color model. Cyan stands for <b>Cyan</b> <b>Magenta</b> <b>Yellow</b> <b>Key</b> (or black).</p> <h2>ATTRIBUTES</h2> <h3>cyan</h3> <h3>c</h3>
<p>Set/Get the cyan component of this Color.</p> <h3>magenta</h3> <h3>m</h3>
<p>Set/Get the magenta component of this Color.</p> <h3>yellow</h3> <h3>y</h3>
<p>Set/Get the yellow component of this Color.</p> <h3>key</h3> <h3>k</h3>
<p>Set/Get the key (black) component of this Color.</p> <h3>name</h3>
<p>Get the name of this color. Only valid if the color was created by name.</p> <h2>METHODS</h2> <h3>as_string</h3>
<p>Get a string version of this Color in the form of:</p>
<p>CYAN,MAGENTA,YELLOW,KEY</p> <h3>as_percent_string</h3>
<p>Return a percent formatted value for this color.</p> <h3>as_array</h3>
<p>Get the CMYK values as an array</p> <h3>equal_to</h3>
<p>Compares this color to the provided one. Returns 1 if true, else 0;</p> <h3>not_equal_to</h3>
<p>The opposite of &quot;equal_to&quot;.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Cold Hard Code, LLC.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
