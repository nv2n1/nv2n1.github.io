---
title: "Math::Cephes::Fraction(3)"
name: "math-cephes-fraction"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-cephes-fraction/"
description: "Math::Cephes::Fraction – This module is a layer on top of the basic routines in the cephes math library to handle fractions."
---

<pre>  Math::Cephes::Fraction - Perl interface to the cephes math fraction routines
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Cephes::Fraction qw(fract);
  my $f1 = fract(2,3);          # $f1 = 2/3
  my $f2 = fract(3,4);          # $f2 = 3/4
  my $f3 = $f1-&gt;radd($f2);      # $f3 = $f1 + $f2</code></pre><h2>DESCRIPTION</h2>
<p>This module is a layer on top of the basic routines in the cephes math library to handle fractions. A fraction object is created via any of the following syntaxes:</p>

<pre>  my $f = Math::Cephes::Fraction-&gt;new(3, 2);  # $f = 3/2
  my $g = new Math::Cephes::Fraction(5, 3);   # $g = 5/3
  my $h = fract(7, 5);                        # $h = 7/5
</pre>
<p>the last one being available by importing <i>:fract</i>. If no arguments are specified, as in</p>

<pre>  my $h = fract();
</pre>
<p>then the defaults $z = 0/1 are assumed. The numerator and denominator of a fraction are represented respectively by</p>

<pre>   $f-&gt;{n}; $f-&gt;{d}
</pre>
<p>or, as methods,</p>

<pre>  $f-&gt;n;  $f-&gt;d;
</pre>
<p>and can be set according to</p>

<pre>  $f-&gt;{n} = 4; $f-&gt;{d} = 9;
</pre>
<p>or, again, as methods,</p>

<pre> $f-&gt;n(4)  ; $f-&gt;(d) = 9;
</pre>
<p>The fraction can be printed out as</p>

<pre>  print $f-&gt;as_string;
</pre>
<p>or as a mixed fraction as</p>

<pre>  print $f-&gt;as_mixed_string;
</pre>
<p>These routines reduce the fraction to its basic form before printing. This uses the <i>euclid</i> routine which finds the greatest common divisor of two numbers, as follows:</p>

<pre> ($gcd, $m_reduced, $n_reduced) = euclid($m, $n);
</pre>
<p>which returns the greatest common divisor of $m and $n, as well as the result of reducing $m and $n by $gcd</p>
<p>A summary of the basic routines is as follows.</p>

<pre> $x = fract(3, 4);       #  x = 3 / 4
 $y = fract(2, 3);       #  y = 2 / 3
 $z = $x-&gt;radd( $y );    #  z = x + y
 $z = $x-&gt;rsub( $y );    #  z = x - y
 $z = $x-&gt;rmul( $y );    #  z = x * y
 $z = $x-&gt;rdiv( $y );    #  z = x / y
 print $z-&gt;{n}, ' ', $z-&gt;{d};  # prints numerator and denominator of $z
 print $z-&gt;as_string;         # prints the fraction $z
 print $z-&gt;as_mixed_string;   # converts $z to a mixed fraction, then prints it
 $m = 60;
 $n = 144;
 ($gcd, $m_reduced, $n_reduced) = euclid($m, $n);
</pre> <h2>BUGS</h2>
<p>Please report any to Randy Kobes &lt;randy@theoryx5.uwinnipeg.ca&gt;</p> <h2>SEE ALSO</h2>
<p>For the basic interface to the cephes fraction routines, see Math::Cephes. See also Math::Fraction for a more extensive interface to fraction routines.</p> <h2>COPYRIGHT</h2>
<p>The C code for the Cephes Math Library is Copyright 1984, 1987, 1989, 2002 by Stephen L. Moshier, and is available at http://www.netlib.org/cephes/. Direct inquiries to 30 Frost Street, Cambridge, MA 02140.</p>
<p>The perl interface is copyright 2000, 2002 by Randy Kobes. This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
