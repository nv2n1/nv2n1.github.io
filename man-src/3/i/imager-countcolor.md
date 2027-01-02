---
title: "Imager::CountColor(3)"
name: "imager-countcolor"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-countcolor/"
description: "Imager::CountColor – demonstrates writing a simple function using Imager."
---

<p>Imager::CountColor – demonstrates writing a simple function using Imager.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  use Imager::CountColor;
  my $im = Imager-&gt;new(...); # some Imager image
  ...; # some sort of manipulation
  print count_color($im, $color_object);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a simple demonstration of how to create an XS module that works with Imager objects.</p>
<p>You may want to copy the source for this module as a start.</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::Filter::DynTest</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p>
