---
title: "Chart::Clicker::Drawing::ColorAllocator(3)"
name: "chart-clicker-drawing-colorallocator"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-drawing-colorallocator/"
description: "Chart::Clicker::Drawing::ColorAllocator – Color picker"
---

<p>Chart::Clicker::Drawing::ColorAllocator – Color picker</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graphics::Color::RGB;
    use Chart::Clicker::Drawing::ColorAllocator;
    my $ca = Chart::Clicker::Drawing::ColorAllocator-&gt;new({
        colors =&gt; [
            Graphics::Color::RGB-&gt;new(
                red =&gt; 1.0, green =&gt; 0, blue =&gt; 0, alpha =&gt; 1.0
            ),
            #...
        ]
    });
    my $red = $ca-&gt;get(0);
    #or let Chart::Clicker autmatically pick complementing colors for you
    my $ca2 = Chart::Clicker::Drawing::ColorAllocator-&gt;new({
        seed_hue =&gt; 0, #red
    });</code></pre><h2>DESCRIPTION</h2>
<p>Allocates colors for use in the chart. The position in the color allocator corresponds to the series that will be colored.</p> <h2>AUTOMATIC COLOR ALLOCATION</h2>
<p>This module has the capacity to automatically allocate 96 individual colors using Color::Scheme. It does so by picking 4 hues equally spaced in the color wheel from the &quot;seed_hue&quot; (0 (red) would be complimented by 270 (blue), 180 (green) and 90 (yellow)). After those colors are allocated it moves on to picking from the colors between those ( 45, 135, 215, 305 ) etc. Once all values of &quot;hues&quot; have been utilized, it repeats them using a different shade. This has the effect of generating evenly spaced complementing colors to ensure colors are well ditinguishable from one another and have appropriate contrast.</p> <h3>position</h3>
<p>Gets the current position.</p> <h2>ATTRIBUTES</h2> <h3>colors</h3>
<p>An arrayref of colors that will be used for series that Clicker draws.</p> <h3>color_scheme</h3>
<p>A lazy-building Color::Scheme object used to generate the color scheme of the chart;</p> <h3>seed_hue</h3>
<p>The interger value of the first hue used when computing the tetrade color scheme. Setting this will affect the hue of the first color allocated. Subsequent colors will be allocated based on their distance from this color to maintain sifficient contrast between colors. If not specified the seed_hue will default to 270, blue.</p> <h3>hues</h3>
<p>An array reference of evenly spaced seed hues for color allocation. By default it will use the seed hue plus 0, 45, 75, 15, 60 and 30 which is enough to cover all web-safe colors when using a tetrade color scheme.</p> <h3>shade_order</h3>
<p>An array reference of the order in which the different shades of each color will be used for every color scheme generated. It defaults to 1, 3, 0, 2 for optimum color spacing.</p> <h2>METHODS</h2> <h3>add_to_colors</h3>
<p>Add a color to this allocator.</p> <h3>clear_colors</h3>
<p>Clear this allocator's colors</p> <h3>color_count</h3>
<p>Get the number of colors in this allocator.</p> <h3>get_color ($index)</h3>
<p>Gets the color at the specified index. Returns undef if that position has no color.</p> <h3>next</h3>
<p>Returns the next color. Each call to next increments the position, so subsequent calls will return different colors.</p> <h3>allocate_color</h3>
<p>Determines what the next color should be.</p> <h3>reset</h3>
<p>Resets this allocator back to the beginning.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
