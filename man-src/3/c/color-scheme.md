---
title: "Color::Scheme(3)"
name: "color-scheme"
section: "3"
letter: "c"
url: "/docs/linux/man/3-color-scheme/"
description: "Color::Scheme – generate pleasant color schemes"
---

<p>Color::Scheme – generate pleasant color schemes</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    use Color::Scheme;
    my $scheme = Color::Scheme-&gt;new
        -&gt;from_hex('ff0000') # or -&gt;from_hue(0)
        -&gt;scheme('analogic')
        -&gt;distance(0.3)
        -&gt;add_complement(1)
        -&gt;variation('pastel')
        -&gt;web_safe(1)
    my @list = $scheme-&gt;colors();
    # @list = ( "999999","666699","ffffff","99cccc",
    #           "999999","666699","ffffff","9999cc",
    #           "669999","666699","ffffff","99cccc",
    #           "cccccc","996666","ffffff","cccc99" )
    my $set = $scheme-&gt;colorset();
    # $set  = [ [ "999999","666699","ffffff","99cccc", ],
    #           [ "999999","666699","ffffff","9999cc", ],
    #           [ "669999","666699","ffffff","99cccc", ],
    #           [ "cccccc","996666","ffffff","cccc99"  ] ]</code></pre><h2>DESCRIPTION</h2>
<p>This module is a Perl implementation of Color Schemes 2 (&lt;http://wellstyled.com/tools/colorscheme2/&gt;), a color scheme generator. Start by visiting the Color Schemes 2 web site and playing with the colors. When you want to generate those schemes on the fly, begin using this module. The descriptions herein don't make too much sense without actually seeing the colorful results.</p>
<p>Henceforth, paragraphs in quotes denote documentation copied from Color Schemes 2.</p>
<p>&quot;Important note: This tool <i>doesn't use the standard HSV or HSB model</i> (the same HSV/HSB values ie. in Photoshop describe different colors!). The color wheel used here differs from the RGB spectre used on computer screens, it's more in accordance with the classical color theory. This is also why some colors (especially shades of blue) make less bright shades than the basic colors of the RGB-model. In plus, the RGB-model uses red-green-blue as primary colors, but the red-yellow-blue combination is used here. This deformation also causes incompatibility in color conversions from RGB-values. Therefore, the RGB input (eg. the HTML hex values like #F854A9) is not exact, the conversion is rough and sometimes may produce slightly different color.&quot;</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The &quot;new&quot; method will return a new &quot;Color::Scheme&quot; object.</p> <h3>colors</h3>
<p>Returns an array of 4, 8, 12 or 16 colors in &quot;RRGGBB&quot; hexidecimal notation (without a leading &quot;#&quot;) depending on the color scheme and addComplement parameter. For each set of four, the first is usually the most saturated color, the second a darkened version, the third a pale version and fourth a less-pale version.</p>
<p>For example: With a contrast scheme, &quot;<b>colors()</b>&quot; would return eight colors. Indexes 1 and 5 could be background colors, 2 and 6 could be foreground colors.</p>
<p>Trust me, it's much better if you check out the Color Scheme web site, whose URL is listed in in &quot;DESCRIPTION&quot;.</p> <h3>colorset</h3>
<p>Returns a list of lists of the colors in groups of four. This method simply allows you to reference a color in the scheme by its group isntead of its absolute index in the list of colors. I am assuming that &quot;<b>colorset()</b>&quot; will make it easier to use this module with the templating systems that are out there.</p>
<p>For example, if you were to follow the synopsis, say you wanted to retrieve the two darkest colors from the first two groups of the scheme, which is typically the second color in the group. You could retrieve them with &quot;<b>colors()</b>&quot;:</p>

<pre>    my $first_background  = ($scheme-&gt;colors)[1];
    my $second_background = ($scheme-&gt;colors)[5];
</pre>
<p>Or, with this method,</p>

<pre>    my $first_background  = $scheme-&gt;colorset-&gt;[0][1];
    my $second_background = $scheme-&gt;colorset-&gt;[1][1];
</pre> <h3>from_hue</h3>
<pre>  $scheme-&gt;from_hue( $degrees )
</pre>
<p>Sets the base color hue, where &quot;degrees&quot; is an integer. (Values greater than 359 and less than 0 wrap back around the wheel.)</p>
<p>The default base hue is 0, or bright red.</p> <h3>from_hex</h3>
<pre>  $scheme-&gt;from_hex( $color )
</pre>
<p>Sets the base color to the given color, where &quot;color&quot; is in the hexidecimal form RRGGBB. &quot;color&quot; should not be preceded with a hash (#).</p>
<p>The default base color is the equivalent of #ff0000, or bright red.</p> <h3>add_complement</h3>
<pre>  $scheme-&gt;add_complement( $bool )
</pre>
<p>If $bool is true, an extra set of colors will be produced using the complement of the selected color.</p>
<p>This only works with the analogic color scheme. The default is false.</p> <h3>web_safe</h3>
<pre>  $scheme-&gt;web_safe( $bool )
</pre>
<p>Sets whether the colors returned by &quot;<b>colors()</b>&quot; or &quot;<b>colorset()</b>&quot; will be web-safe.</p>
<p>The default is false.</p> <h3>distance</h3>
<pre>  $scheme-&gt;distance( $float )
</pre>
<p>$float must be a value from 0 to 1. You might use this with the &quot;triade&quot;, &quot;tetrade&quot; or &quot;analogic&quot; color schemes.</p>
<p>The default is 0.5.</p> <h3>scheme</h3>
<pre>  $scheme-&gt;scheme( $name )
</pre>
<p>$name must be a valid color scheme name. See &quot;COLOR SCHEMES&quot;. The default is &quot;mono&quot;.</p> <h3>variation</h3>
<pre>  $scheme-&gt;variation( $name )
</pre>
<p>$name must be a valid color variation name. See &quot;COLOR VARIATIONS&quot;.</p> <h2>COLOR SCHEMES</h2>
<p>The following documentation is adapated (and mostly copied verbatim) from the Color Schemes 2 help. Use one of these scheme names as an argument to the &quot;<b>scheme()</b>&quot; method.</p> <h3>monochromatic (or mono)</h3>
<p>&quot;Monochormatic scheme is based on only one color tint, and uses only variations made by changing its saturation and brightness. Black and white colors are always added. The result is comfortable for eyes, even when using aggressive color. However, it's harder to find accents and highlights.</p>
<p>&quot;The application makes only several monochromatic variants of each color. You'll be able to make others - more or less saturated, lighter or darker. Monochromatic variations are made for each color in other schemes, too.&quot;</p> <h3>contrast</h3>
<p>&quot;Base color is supplemented with its complement (color on the opposite side of the wheel). One warm and one cold color is always created - we have to consider, which one will be dominant, and if the result should look warm, or cold. Suitable monochromatic variations of this two colors may be added to the scheme.&quot;</p> <h3>triade</h3>
<p>&quot;Base color is supplemented with two colors, placed identically on both sides of its complement. Unlike the 'sharp' contrast, this scheme is often more comfortable for the eyes, it's softer, and has more space for balancing warm and cold colors.</p>
<p>&quot;You can use the &quot;<b>distance()</b>&quot; method to set the distance of these colors from the base color complement. The less the value is, the closer the colors are to the contrast color, and are more similar. The best value is between 0.25 and 0.5. Higher values aren't too suitable - except the shift by 60°, which makes another color scheme, the triade:</p>
<p>&quot;The triade is made by three colors evenly distributed on the thirds of the color wheel (by 120 degrees). The triade-schemes are vibrating, full of energy, and have large space to make contrasts, accents and to balance warm and cold colors. You can make the triade in the 'soft contrast' scheme setting the distance to the maximal value, 1.&quot;</p> <h3>tetrade</h3>
<p>&quot;This scheme, also known as 'double-contrast,' is made by a pair of colors and their complements. It's based on the tetrade - the foursome of colors evenly distributed on the fourths of the color wheel (by 90 degreees). The tetrade is very aggressive color scheme, requiring very good planning and very sensitive approach to relations of these colors.</p>
<p>&quot;Less distance between two base colors causes less tension in the result. However, this scheme is always more 'nervous' and 'action' than other schemes. While working with it, we have to take care especially of relations between one color and the complement of its adjacent color - in case of the tetrade (maximum distance 1), good feeling and very sensitive approach are necessary.&quot;</p> <h3>analogic</h3>
<p>&quot;This scheme is made by base color and its adjacent colors - two colors identically on both sides. It always looks very elegantly and clear, the result has less tension and it's uniformly warm, or cold. If a color on the warm-cold border is chosen, the color with opposite 'temperature' may be used for accenting the other two colors.</p>
<p>&quot;You can set the distance of adjacent colors by using &quot;<b>distance()</b>&quot;. Values between 0.25 and 0.5 (15-30 degrees on the wheel) are optimal. You can also add the contrast color; the scheme is then supplemented with the complement of the base color. It must be treated only as a complement - it adds tension to the palette, and it's too aggressive when overused. However, used in details and as accent of main colors, it can be very effective and elegant.&quot;</p> <h2>COLOR VARIATIONS</h2>
<p>&quot;Each of colors in displayed scheme has four variations. These are colors of the same hue, but they differ in the saturation and brightness. ... The very first variation ... is the base variation, which determines the look of the scheme. The other three variations are just additional. Iff the scheme is made by less than four colors, the unused place is used to display variations (or the complement) of the base color.&quot;</p>
<p>Use one of these variation names as an argument to the &quot;<b>variation()</b>&quot; method.</p> <h3>default</h3>
<p>The default preset. Generally pretty nice.</p> <h3>pastel</h3>
<p>Softer colors with added whiteness.</p> <h3>soft</h3>
<p>Darker pastel colors.</p> <h3>light</h3>
<p>Very light, almost washed-out colors.</p> <h3>hard</h3>
<p>Deeper, more-saturated colors.</p> <h3>pale</h3>
<p>Greyer, less-saturated colors.</p> <h2>CREDIT</h2>
<p>Color Schemes 2, its documentation and original JavaScript code are copyright pixy &lt;http://www.wellstyled.com/&gt;</p>
<p>The author has explicitly granted license for this distribution of code to be redistribute as specified in the &quot;COPYRIGHT AND LICENSE&quot; section.</p> <h2>AUTHOR</h2>
<p>Ian Langworth &lt;ian.langworth@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Ian Langworth &lt;ian@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Yanick Champoux &lt;yanick@babyl.dyndns.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Ian Langworth.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
