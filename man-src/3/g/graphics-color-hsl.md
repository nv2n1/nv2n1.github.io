---
title: "Graphics::Color::HSL(3)"
name: "graphics-color-hsl"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-color-hsl/"
description: "Graphics::Color::HSL – HSL color space"
---

<p>Graphics::Color::HSL – HSL color space</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graphics::Color::HSL;
    my $color = Graphics::Color::HSL-&gt;new({
        hue         =&gt; 120,
        saturation  =&gt; .5,
        lightness   =&gt; .25,
    });</code></pre><h2>DESCRIPTION</h2>
<p>Graphics::Color::HSL represents a Color in an RGB color space. HSL stands for <b>Hue</b> <b>Saturation</b> and <b>Lightness</b>.</p> <h2>ATTRIBUTES</h2> <h3>hue</h3> <h3>h</h3>
<p>Set/Get the hue component of this Color.</p> <h3>saturation</h3> <h3>s</h3>
<p>Set/Get the saturation component of this Color.</p> <h3>lightness</h3> <h3>l</h3>
<p>Set/Get the lightness component of this Color.</p> <h3>alpha</h3>
<p>Set/Get the alpha component of this Color.</p> <h3>name</h3>
<p>Get the name of this color. Only valid if the color was created by name.</p> <h2>METHODS</h2> <h3>as_string</h3>
<p>Get a string version of this Color in the form of: HUE,SATURATION,LIGHTNESS,ALPHA</p> <h3>as_percent_string</h3>
<p>Return a percent formatted value for this color. This format is suitable for CSS HSL values.</p> <h3>as_array</h3>
<p>Get the HSL values as an array</p> <h3>as_array_with_alpha</h3>
<p>Get the HSLA values as an array</p> <h3>equal_to</h3>
<p>Compares this color to the provided one. Returns 1 if true, else 0;</p> <h3>not_equal_to</h3>
<p>The opposite of equal_to.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Cold Hard Code, LLC.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
