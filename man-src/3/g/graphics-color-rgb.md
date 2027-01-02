---
title: "Graphics::Color::RGB(3)"
name: "graphics-color-rgb"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-color-rgb/"
description: "Graphics::Color::RGB – RGB color model"
---

<p>Graphics::Color::RGB – RGB color model</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graphics::Color::RGB;
    my $color = Graphics::Color::RGB-&gt;new({
        red     =&gt; 1,
        blue    =&gt; .31,
        green   =&gt; .25,
    });</code></pre><h2>DESCRIPTION</h2>
<p>Graphics::Color::RGB represents a Color in the sRGB color space. Individual color channels are expressed as decimal values from 0 to 1, 0 being a lack of that color (or opaque in the case of alpha) and 1 being full color (or transparent in the case of alpha). If no options are provided then new instance of RGB are opaque white, (that is equivalent to red =&gt; 1, green =&gt; 1, blue =&gt; 1, alpha =&gt; 1).</p>
<p>Convenience methods are supplied to convert to various string values.</p> <h2>ATTRIBUTES</h2> <h3>red</h3> <h3>r</h3>
<p>Set/Get the red component of this Color. Aliased to 'r' as well.</p> <h3>green</h3> <h3>g</h3>
<p>Set/Get the green component of this Color. Aliased to 'g' as well.</p> <h3>blue</h3> <h3>b</h3>
<p>Set/Get the blue component of this Color. Aliased to 'b' as well.</p> <h3>alpha</h3> <h3>a</h3>
<p>Set/Get the alpha component of this Color. Aliased to 'a' as well.</p> <h3>name</h3>
<p>Get the name of this color. Only valid if the color was created by name.</p> <h2>METHODS</h2> <h3>as_string</h3>
<p>Get a string version of this Color in the form of RED,GREEN,BLUE,ALPHA</p> <h3>as_integer_string</h3>
<p>Return an integer formatted value for this color. This format is suitable for CSS RGBA values.</p> <h3>as_css_hex</h3>
<p>Return a hex formatted value with a prepended '#' for use in CSS and HTML.</p> <h3>as_hex_string ( [$prepend] )</h3>
<p>Return a hex formatted value for this color. The output ignores the alpha channel because, per the W3C, there is no hexadecimal notiation for an RGBA value. Optionally allows you to include a string that will be prepended. This is a common way to add the &quot;#&quot;.</p> <h3>as_percent_string</h3>
<p>Return a percent formatted value for this color. This format is suitable for CSS RGBA values.</p> <h3>as_array</h3>
<p>Get the RGB values as an array.</p> <h3>as_array_with_alpha</h3>
<p>Get the RGBA values as an array</p> <h3>equal_to</h3>
<p>Compares this color to the provided one. Returns 1 if true, else 0;</p> <h3>not_equal_to</h3>
<p>The opposite of equal_to.</p> <h3>from_color_library ($color_id)</h3>
<p>Attempts to retrieve the specified color-id using Color::Library. The result is then converted into a Graphics::Color::RGB object.</p> <h3>from_hex_string($hex)</h3>
<p>Attempts to create a Graphics::Color::RGB object from a hex string. Works with or without the leading # and with either 3 or 6 character hex strings.</p> <h3>to_hsl</h3>
<p>Creates this RGB color in HSL space. Returns a Graphics::Color::HSL object.</p> <h3>to_hsv</h3>
<p>Creates this RGB color in HSV space. Returns a Graphics::Color::HSV object.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Cold Hard Code, LLC.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
