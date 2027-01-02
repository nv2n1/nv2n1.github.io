---
title: "Graphics::Color(3)"
name: "graphics-color"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-color/"
description: "Graphics::Color – Device and library agnostic color spaces."
---

<p>Graphics::Color – Device and library agnostic color spaces.</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>  my $color = Graphics::Color::RGB-&gt;new(
      red =&gt; .5, green =&gt; .5, blue =&gt; .5, alpha =&gt; .5
  );
  say $color-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>Graphics color is a device and library agnostic system for creating and manipulating colors in various color spaces.</p> <h2>DISCLAIMER</h2>
<p>I'm not an art student or a wizard of arcane color knowledge. I'm a normal programmer with a penchant for things graphical. Hence this module is likely incomplete in some places. Patches are encouraged. I've intentions of adding more color spaces as well as conversion routines (where applicable).</p> <h2>COLOR TYPES</h2>
<p>The following color types are supported.</p>
<p>CMYK</p>
<p>HSL</p>
<p>HSV</p>
<p>RGB</p>
<p>YIQ</p>
<p>YUV</p> <h2>METHODS</h2> <h3>derive</h3>
<p>Clone this color but allow one of more of it's attributes to change by passing in a hashref of options:</p>

<pre>  my $new = $color-&gt;derive({ attr =&gt; $newvalue });
</pre>
<p>The returned color will be identical to the cloned one, save the attributes specified.</p> <h3>equal_to</h3>
<p>Compares this color to the provided one. Returns 1 if true, else 0;</p> <h3>not_equal_to</h3>
<p>The opposite of equal_to.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Cold Hard Code, LLC.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
