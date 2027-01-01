---
title: "PDF::API2::Resource::Font::SynFont(3)"
name: "pdf-api2-resource-font-synfont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-resource-font-synfont/"
description: "PDF::API2::Resource::Font::SynFont – Module for creating synthetic Fonts."
---

<p>PDF::API2::Resource::Font::SynFont – Module for creating synthetic Fonts.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $pdf = PDF::API2-&gt;new();
    my $base_font = $pdf-&gt;font('Helvetica');
    # Create a condensed synthetic font
    my $condensed = $pdf-&gt;synthetic_font($base_font, hscale =&gt; 80);
    # Compare the two fonts
    my $text = $pdf-&gt;page-&gt;text();
    $text-&gt;font($base_font, 18);
    $text-&gt;distance(72, 720);
    $text-&gt;text('Hello World!');
    $text-&gt;font($condensed, 18);
    $text-&gt;distance(0, -36);
    $text-&gt;text('Hello World!');
    $pdf-&gt;save('sample.pdf');</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to create a custom font based on an existing font, adjusting the scale, stroke thickness, angle, and other properties of each glyph.</p> <h2>FONT OPTIONS</h2> <h3>hscale</h3>
<p>A percentage to condense (less than 100) or expand (greater than 100) the glyphs horizontally.</p> <h3>angle</h3>
<p>A number of degrees to lean the glyphs to the left (negative angle) or to the right (positive angle).</p> <h3>bold</h3>
<p>A stroke width, in thousandths of a text unit, to add to the glyph's outline, creating a bold effect.</p> <h3>smallcaps</h3>
<p>Set to true to replace lower-case characters with small versions of their upper-case glyphs.</p> <h3>space</h3>
<p>Additional space, in thousandths of a text unit, to add between glyphs.</p>
