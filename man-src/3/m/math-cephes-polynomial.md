---
title: "Math::Cephes::Polynomial(3)"
name: "math-cephes-polynomial"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-cephes-polynomial/"
description: "Math::Cephes::Polynomial – Perl interface to the cephes math polynomial routines"
---

<p>Math::Cephes::Polynomial – Perl interface to the cephes math polynomial routines</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Cephes::Polynomial qw(poly);
  # 'poly' is a shortcut for Math::Cephes::Polynomial-&gt;new
  require Math::Cephes::Fraction; # if coefficients are fractions
  require Math::Cephes::Complex;  # if coefficients are complex
  my $a = poly([1, 2, 3]);           # a(x) = 1 + 2x + 3x^2
  my $b = poly([4, 5, 6, 7];         # b(x) = 4 + 5x + 6x^2 + 7x^3
  my $c = $a-&gt;add($b);               # c(x) = 5 + 7x + 9x^2 + 7x^3
  my $cc = $c-&gt;coef;
  for (my $i=0; $i&lt;4; $i++) {
     print "term $i: $cc-&gt;[$i]\n";
  }
  my $x = 2;
  my $r = $c-&gt;eval($x);
  print "At x=$x, c(x) is $r\n";
  my $u1 = Math::Cephes::Complex-&gt;new(2,1);
  my $u2 = Math::Cephes::Complex-&gt;new(1,-3);
  my $v1 = Math::Cephes::Complex-&gt;new(1,3);
  my $v2 = Math::Cephes::Complex-&gt;new(2,4);
  my $z1 = Math::Cephes::Polynomial-&gt;new([$u1, $u2]);
  my $z2 = Math::Cephes::Polynomial-&gt;new([$v1, $v2]);
  my $z3 = $z1-&gt;add($z2);
  my $z3c = $z3-&gt;coef;
  for (my $i=0; $i&lt;2; $i++) {
     print "term $i: real=$z3c-&gt;{r}-&gt;[$i], imag=$z3c-&gt;{i}-&gt;[$i]\n";
  }
  $r = $z3-&gt;eval($x);
  print "At x=$x, z3(x) has real=", $r-&gt;r, " and imag=", $r-&gt;i, "\n";
  my $a1 = Math::Cephes::Fraction-&gt;new(1,2);
  my $a2 = Math::Cephes::Fraction-&gt;new(2,1);
  my $b1 = Math::Cephes::Fraction-&gt;new(1,2);
  my $b2 = Math::Cephes::Fraction-&gt;new(2,2);
  my $f1 = Math::Cephes::Polynomial-&gt;new([$a1, $a2]);
  my $f2 = Math::Cephes::Polynomial-&gt;new([$b1, $b2]);
  my $f3 = $f1-&gt;add($f2);
  my $f3c = $f3-&gt;coef;
  for (my $i=0; $i&lt;2; $i++) {
     print "term $i: num=$f3c-&gt;{n}-&gt;[$i], den=$f3c-&gt;{d}-&gt;[$i]\n";
  }
  $r = $f3-&gt;eval($x);
  print "At x=$x, f3(x) has num=", $r-&gt;n, " and den=", $r-&gt;d, "\n";
  $r = $f3-&gt;eval($a1);
  print "At x=", $a1-&gt;n, "/", $a1-&gt;d,
      ", f3(x) has num=", $r-&gt;n, " and den=", $r-&gt;d, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module is a layer on top of the basic routines in the cephes math library to handle polynomials. In the following, a Math::Cephes::Polynomial object is created as</p>

<pre>  my $p = Math::Cephes::Polynomial-&gt;new($arr_ref);
</pre>
<p>where $arr_ref is a reference to an array which can consist of one of</p>
<ul> <li>floating point numbers, for polynomials with floating point coefficients,</li> <li><i>Math::Cephes::Fraction</i> or <i>Math::Fraction</i> objects, for polynomials with fractional coefficients,</li> <li><i>Math::Cephes::Complex</i> or <i>Math::Complex</i> objects, for polynomials with complex coefficients,</li>
</ul>
<p>The maximum degree of the polynomials handled is set by default to 256 - this can be changed by setting <i>$Math::Cephes::Polynomial::MAXPOL</i><i></i>.</p>
<p>A copy of a <i>Math::Cephes::Polynomial</i> object may be done as</p>

<pre>  my $p_copy = $p-&gt;new();
</pre>
<p>and a string representation of the polynomial may be gotten through</p>

<pre>  print $p-&gt;as_string;
</pre> <h3>Methods</h3>
<p>The following methods are available.</p>
<dl> 
<dt><i>coef</i>: get coefficients of the polynomial</dt> 
<dd> <pre> SYNOPSIS:
 my $c = $p-&gt;coef;
 DESCRIPTION:
    </pre> <p>This returns an array reference containing the coefficients of the polynomial.</p> </dd> 
<dt><i>clr</i>: set a polynomial identically equal to zero</dt> 
<dd> <pre> SYNOPSIS:
 $p-&gt;clr($n);
 DESCRIPTION:
    </pre> <p>This sets the coefficients of the polynomial identically to 0, up to $p-&gt;[$n]. If $n is omitted, all elements are set to 0.</p> </dd> 
<dt><i>add</i>: add two polynomials</dt> 
<dd> <pre> SYNOPSIS:
 $c = $a-&gt;add($b);
 DESCRIPTION:
    </pre> <p>This sets $c equal to $a + $b.</p> </dd> 
<dt><i>sub</i>: subtract two polynomials</dt> 
<dd> <pre> SYNOPSIS:
 $c = $a-&gt;sub($b);
 DESCRIPTION:
    </pre> <p>This sets $c equal to $a - $b.</p> </dd> 
<dt><i>mul</i>: multiply two polynomials</dt> 
<dd> <pre> SYNOPSIS:
 $c = $a-&gt;mul($b);
 DESCRIPTION:
    </pre> <p>This sets $c equal to $a * $b.</p> </dd> 
<dt><i>div</i>: divide two polynomials</dt> 
<dd> <pre> SYNOPSIS:
 $c = $a-&gt;div($b);
 DESCRIPTION:
    </pre> <p>This sets $c equal to $a / $b, expanded by a Taylor series. Accuracy is approximately equal to the degree of the polynomial, with an internal limit of about 16.</p> </dd> 
<dt><i>sbt</i>: change of variables</dt> 
<dd> <pre> SYNOPSIS:
 $c = $a-&gt;sbt($b);
 DESCRIPTION:
    </pre> <p>If a(x) and b(x) are polynomials, then</p>  <pre>     c(x) = a(b(x))
    </pre> <p>is a polynomial found by substituting b(x) for x in a(x). This method is not available for polynomials with complex coefficients.</p> </dd> 
<dt><i>eval</i>: evaluate a polynomial</dt> 
<dd> <pre> SYNOPSIS:
 $s = $a-&gt;eval($x);
 DESCRIPTION:
    </pre> <p>This evaluates the polynomial at the value $x. The returned value is of the same type as that used to represent the coefficients of the polynomial.</p> </dd> 
<dt><i>sqt</i>: square root of a polynomial</dt> 
<dd> <pre> SYNOPSIS:
 $b = $a-&gt;sqt();
 DESCRIPTION:
    </pre> <p>This finds the square root of a polynomial, evaluated by a Taylor expansion. Accuracy is approximately equal to the degree of the polynomial, with an internal limit of about 16. This method is not available for polynomials with complex coefficients.</p> </dd> 
<dt><i>sin</i>: sine of a polynomial</dt> 
<dd> <pre> SYNOPSIS:
 $b = $a-&gt;sin();
 DESCRIPTION:
    </pre> <p>This finds the sine of a polynomial, evaluated by a Taylor expansion. Accuracy is approximately equal to the degree of the polynomial, with an internal limit of about 16. This method is not available for polynomials with complex coefficients.</p> </dd> 
<dt><i>cos</i>: cosine of a polynomial</dt> 
<dd> <pre> SYNOPSIS:
 $b = $a-&gt;cos();
 DESCRIPTION:
    </pre> <p>This finds the cosine of a polynomial, evaluated by a Taylor expansion. Accuracy is approximately equal to the degree of the polynomial, with an internal limit of about 16. This method is not available for polynomials with complex coefficients.</p> </dd> 
<dt><i>atn</i>: arctangent of the ratio of two polynomials</dt> 
<dd> <pre> SYNOPSIS:
 $c = $a-&gt;atn($b);
 DESCRIPTION:
    </pre> <p>This finds the arctangent of the ratio $a / $b of two polynomial, evaluated by a Taylor expansion. Accuracy is approximately equal to the degree of the polynomial, with an internal limit of about 16. This method is not available for polynomials with complex coefficients.</p> </dd> 
<dt><i>rts</i>: roots of a polynomial</dt> 
<dd> <pre> SYNOPSIS:
  my $w = Math::Cephes::Polynomial-&gt;new([-2, 0, -1, 0, 1]);
  my ($flag, $r) = $w-&gt;rts();
  for (my $i=0; $i&lt;4; $i++) {
    print &quot;Root $i has real=&quot;, $r-&gt;[$i]-&gt;r, &quot; and imag=&quot;, $r-&gt;[$i]-&gt;i, &quot;\n&quot;;
  }
 DESCRIPTION:
    </pre> <p>This finds the roots of a polynomial. <i>$flag</i><i></i>, if non-zero, indicates a failure of some kind. <i></i><i>$roots</i><i></i> in an array reference of <i>Math::Cephes::Complex</i> objects holding the real and complex values of the roots found. This method is not available for polynomials with complex coefficients.</p>  <pre> ACCURACY:
    </pre> <p>Termination depends on evaluation of the polynomial at the trial values of the roots. The values of multiple roots or of roots that are nearly equal may have poor relative accuracy after the first root in the neighborhood has been found.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any to Randy Kobes &lt;randy@theoryx5.uwinnipeg.ca&gt;</p> <h2>COPYRIGHT</h2>
<p>The C code for the Cephes Math Library is Copyright 1984, 1987, 1989, 2002 by Stephen L. Moshier, and is available at http://www.netlib.org/cephes/. Direct inquiries to 30 Frost Street, Cambridge, MA 02140.</p>
<p>The perl interface is copyright 2000, 2002 by Randy Kobes. This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
