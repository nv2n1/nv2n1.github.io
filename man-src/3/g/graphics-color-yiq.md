---
title: "Graphics::Color::YIQ(3)"
name: "graphics-color-yiq"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-color-yiq/"
description: "Graphics::Color::YIQ – YIQ color space"
---

<p>Graphics::Color::YIQ – YIQ color space</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graphics::Color::YIQ;
    my $color = Graphics::Color::YIQ-&gt;new({
        luminance   =&gt; 0.5,
        in_phase    =&gt; .5,
        quadrature  =&gt; .25,
    });</code></pre><h2>DESCRIPTION</h2>
<p>Graphics::Color::YIQ represents a Color in an YIQ color space.</p> <h2>DISCLAIMER</h2>
<p>I couldn't find clear information on the bounds of each value, so at the moment there are none.</p> <h2>ATTRIBUTES</h2> <h3>luminance</h3> <h3>y</h3>
<p>Set/Get the luminance component of this Color.</p> <h3>in_phase</h3> <h3>i</h3>
<p>Set/Get the in_phase component of this Color.</p> <h3>quadrature</h3> <h3>q</h3>
<p>Set/Get the quadrature component of this Color.</p> <h3>name</h3>
<p>Get the name of this color. Only valid if the color was created by name.</p> <h3>not_equal_to</h3>
<p>The opposite of equal_to.</p> <h2>METHODS</h2> <h3>as_string</h3>
<p>Get a string version of this Color in the form of LUMINANCE,IN-PHASE,QUADRATURE</p> <h3>as_array</h3>
<p>Get the YIQ values as an array</p> <h3>equal_to</h3>
<p>Compares this color to the provided one. Returns 1 if true, else 0;</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Cold Hard Code, LLC.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
