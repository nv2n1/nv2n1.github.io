---
title: "Bit::Vector::Minimal(3)"
name: "bit-vector-minimal"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bit-vector-minimal/"
description: "Bit::Vector::Minimal – Object-oriented wrapper around vec()"
---

<p>Bit::Vector::Minimal – Object-oriented wrapper around vec()</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bit::Vector::Minimal;
  my $vec = Bit::Vector-&gt;new(size =&gt; 8, width =&gt; 1, endianness =&gt; "little");
  # These are the defaults
  $vec-&gt;set(1); # $vec's internal vector now looks like "00000010"
  $vec-&gt;get(3); # 0</code></pre><h2>DESCRIPTION</h2>
<p>This is a much simplified, lightweight version of Bit::Vector, and wraps Perl's (sometimes confusing) &quot;vec&quot; function in an object-oriented abstraction.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new bit vector. By default, this creates a one-byte vector with 8 one-bit &quot;slots&quot;, with bit zero on the right of the bit pattern. These settings can be changed by passing parameters to the constructor: &quot;size&quot; will alter the size in bits of the vector; &quot;width&quot; will alter the width of the slots. The module will die if &quot;width&quot; is not an integer divisor of &quot;size&quot;. &quot;endianness&quot; controls whether the zeroth place is on the right or the left of the bit vector.</p> <h3>set(POS[, VALUE])</h3>
<p>Sets the bit or slot at position &quot;POS&quot; to value &quot;VALUE&quot; or &quot;all bits on&quot; if &quot;VALUE&quot; is not given.</p> <h3>get(POS)</h3>
<p>Returns the bit or slot at position &quot;POS&quot;.</p> <h3>display</h3>
<p>Display the vector. For debugging purposes.</p> <h2>AUTHOR</h2>
<p>Current maintainer: Tony Bowden</p>
<p>Original author: Simon Cozens</p> <h2>BUGS and QUERIES</h2>
<p>Please direct all correspondence regarding this module to: <br/> bug-Bit-Vector-Minimal@rt.cpan.org</p> <h2>SEE ALSO</h2>
<p>Bit::Vector</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003, 2004 by Kasei</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
