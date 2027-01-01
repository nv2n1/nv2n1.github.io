---
title: "Mail::SpamAssassin::HTML::Color(3)"
name: "mail-spamassassin-html-color"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-html-color/"
description: "Mail::SpamAssassin::HTML::Color – A class to parse and manipulate CSS color values"
---

<p>Mail::SpamAssassin::HTML::Color – A class to parse and manipulate CSS color values</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::SpamAssassin::HTML::Color;
  my $color = Mail::SpamAssassin::HTML::Color-&gt;new('rgba(255, 0, 153, 0.5)');
  $color-&gt;blend([255, 255, 255]);
  my $distance = $color-&gt;distance([0, 0, 0]);
  print "$color";  # Outputs the color as a hex string</code></pre><h2>DESCRIPTION</h2>
<p>This class provides methods to parse various CSS color formats, blend them with a background color, calculate the distance between two colors, and convert the color to a hex string.</p> <h2>METHODS</h2> <h3>new($color)</h3>
<p>Creates a new color object from a CSS color string.</p> <h3>blend($background)</h3>
<p>Blends the color with the given background color. Modifies the color in-place and returns the modified object.</p> <h3>distance($other_color)</h3>
<p>Calculates the distance between the current color and another color using a brightness-weighted geometric formula.</p> <h3>as_hex</h3>
<p>Returns the color as a hex string with a leading '#'.</p> <h3>as_array</h3>
<p>Returns the color as an array of RGB values.</p>
