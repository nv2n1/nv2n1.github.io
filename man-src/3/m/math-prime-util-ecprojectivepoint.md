---
title: "Math::Prime::Util::ECProjectivePoint(3)"
name: "math-prime-util-ecprojectivepoint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-prime-util-ecprojectivepoint/"
description: "Math::Prime::Util::ECProjectivePoint – Elliptic curve operations for projective points"
---

<p>Math::Prime::Util::ECProjectivePoint – Elliptic curve operations for projective points</p> <h2>VERSION</h2>
<p>Version 0.74</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create a point on a curve (a,b,n) with coordinates 0,1
  my $ECP = Math::Prime::Util::ECProjectivePoint-&gt;new($c, $n, 0, 1);
  # scalar multiplication by $k.
  $ECP-&gt;mul($k);
  # add two points on the same curve
  $ECP-&gt;add($ECP2);
  say "P = O" if $ECP-&gt;is_infinity();</code></pre><h2>DESCRIPTION</h2>
<p>This really should just be in Math::EllipticCurve.</p>
<p>To write.</p> <h2>FUNCTIONS</h2> <h3>new</h3>
<pre>  $point = Math::Prime::Util::ECProjectivePoint-&gt;new(c, n, x, z);
</pre>
<p>Returns a new point on the curve defined by the Montgomery parameter c.</p> <h3>c</h3> <h3>n</h3>
<p>Returns the &quot;c&quot;, &quot;d&quot;, or &quot;n&quot; values that describe the curve.</p> <h3>d</h3>
<p>Returns the precalculated value of &quot;int( (c + 2) / 4 )&quot;.</p> <h3>x</h3> <h3>z</h3>
<p>Returns the &quot;x&quot; or &quot;z&quot; values that define the point on the curve.</p> <h3>f</h3>
<p>Returns a possible factor found after &quot;normalize&quot;.</p> <h3>add</h3>
<p>Takes another point on the same curve as an argument and adds it this point.</p> <h3>double</h3>
<p>Double the current point on the curve.</p> <h3>mul</h3>
<p>Takes an integer and performs scalar multiplication of the point.</p> <h3>is_infinity</h3>
<p>Returns true if the point is (0,1), which is the point at infinity for the affine coordinates.</p> <h3>copy</h3>
<p>Returns a copy of the point.</p> <h3>normalize</h3>
<p>Performs an extended GCD operation to make &quot;z=1&quot;. If a factor of &quot;n&quot; is found it is put in &quot;f&quot;.</p> <h2>SEE ALSO</h2>
<p>Math::EllipticCurve::Prime</p>
<p>This really should just be in a Math::EllipticCurve module.</p> <h2>AUTHORS</h2>
<p>Dana Jacobsen &lt;dana@acm.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2013 by Dana Jacobsen &lt;dana@acm.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
