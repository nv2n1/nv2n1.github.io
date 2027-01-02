---
title: "Graphics::Color::YUV(3)"
name: "graphics-color-yuv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-color-yuv/"
description: "Graphics::Color::YUV – YUV color space"
---

<p>Graphics::Color::YUV – YUV color space</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graphics::Color::YUV;
    my $color = Graphics::Color::YUV-&gt;new({
        luma            =&gt; .5,
        blue_luminance  =&gt; .5,
        red_luminance   =&gt; .25,
    });</code></pre><h2>DESCRIPTION</h2>
<p>Graphics::Color::YUV represents a Color in an Y'UV color space.</p> <h2>ATTRIBUTES</h2> <h3>luma</h3> <h3>y</h3>
<p>Set/Get the luma (Y') component of this Color. Aliased to y.</p> <h3>blue_luminance</h3> <h3>u</h3>
<p>Set/Get the blue_luminance component of this Color. Aliased to u.</p> <h3>red_luminance</h3> <h3>v</h3>
<p>Set/Get the red_luminance component of this Color. Aliased to v.</p> <h2>METHODS</h2> <h3>name</h3>
<p>Get the name of this color. Only valid if the color was created by name.</p> <h3>as_string</h3>
<p>Get a string version of this Color in the form of: LUMA,BLUE_LUMINENCE,RED_LUMINANCE</p> <h3>as_array</h3>
<p>Get the YUV values as an array</p> <h3>equal_to</h3>
<p>Compares this color to the provided one. Returns 1 if true, else 0;</p> <h3>not_equal_to</h3>
<p>The opposite of equal_to.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Cold Hard Code, LLC.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
