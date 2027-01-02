---
title: "Perl::Critic::Policy::Community::MultidimensionalArrayEmulation(3)"
name: "perl-critic-policy-community-multidimensionalarrayemulation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-multidimensionalarrayemulation/"
description: "Perl::Critic::Policy::Community::MultidimensionalArrayEmulation – Don't use multidimensional array emulation"
---

<p>Perl::Critic::Policy::Community::MultidimensionalArrayEmulation – Don't use multidimensional array emulation</p> <h2>DESCRIPTION</h2>
<p>When used with the &quot;@&quot; or &quot;%&quot; sigils, a list in a hash subscript (&quot;{}&quot;) will access multiple elements of the hash as a slice. With the &quot;$&quot; sigil however, it accesses the single element at the key defined by joining the list with the subscript separator $;. This feature is known as &quot;Multi-dimensional array emulation&quot; in perldata and provided a way to emulate a multidimensional structure before Perl 5 introduced references. Perl now supports true multidimensional structures, so this feature is now unnecessary in most cases.</p>
<p>In Perl 5.34 or newer, or automatically under &quot;use v5.36&quot; or newer, &quot;&quot;The 'multidimensional' feature&quot; in feature can be disabled to remove this syntax from the parser.</p>

<pre>  $foo{$x,$y,$z}   # not ok
  $foo{qw(a b c)}  # not ok
  $foo{$x}{$y}{$z} # ok
  @foo{$x,$y,$z}   # ok
</pre> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
