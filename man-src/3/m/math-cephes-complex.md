---
title: "Math::Cephes::Complex(3)"
name: "math-cephes-complex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-cephes-complex/"
description: "Math::Cephes::Complex – This module is a layer on top of the basic routines in the cephes math library to handle complex numbers."
---

<pre>  Math::Cephes::Complex - Perl interface to the cephes complex number routines
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Cephes::Complex qw(cmplx);
  my $z1 = cmplx(2,3);          # $z1 = 2 + 3 i
  my $z2 = cmplx(3,4);          # $z2 = 3 + 4 i
  my $z3 = $z1-&gt;radd($z2);      # $z3 = $z1 + $z2</code></pre><h2>DESCRIPTION</h2>
<p>This module is a layer on top of the basic routines in the cephes math library to handle complex numbers. A complex number is created via any of the following syntaxes:</p>

<pre>  my $f = Math::Cephes::Complex-&gt;new(3, 2);   # $f = 3 + 2 i
  my $g = new Math::Cephes::Complex(5, 3);    # $g = 5 + 3 i
  my $h = cmplx(7, 5);                        # $h = 7 + 5 i
</pre>
<p>the last one being available by importing <i>cmplx</i>. If no arguments are specified, as in</p>

<pre> my $h = cmplx();
</pre>
<p>then the defaults $z = 0 + 0 i are assumed. The real and imaginary part of a complex number are represented respectively by</p>

<pre>   $f-&gt;{r}; $f-&gt;{i};
</pre>
<p>or, as methods,</p>

<pre>   $f-&gt;r;  $f-&gt;i;
</pre>
<p>and can be set according to</p>

<pre>  $f-&gt;{r} = 4; $f-&gt;{i} = 9;
</pre>
<p>or, again, as methods,</p>

<pre>  $f-&gt;r(4);   $f-&gt;i(9);
</pre>
<p>The complex number can be printed out as</p>

<pre>  print $f-&gt;as_string;
</pre>
<p>A summary of the usage is as follows.</p>
<dl> 
<dt><i>csin</i>: Complex circular sine</dt> 
<dd> <pre> SYNOPSIS:
 # void csin();
 # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;csin;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
 DESCRIPTION:
 If
     z = x + iy,
 then
     w = sin x  cosh y  +  i cos x sinh y.
    </pre> </dd> 
<dt><i>ccos</i>: Complex circular cosine</dt> 
<dd> <pre> SYNOPSIS:
 # void ccos();
 # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;ccos;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
 DESCRIPTION:
 If
     z = x + iy,
 then
     w = cos x  cosh y  -  i sin x sinh y.
    </pre> </dd> 
<dt><i>ctan</i>: Complex circular tangent</dt> 
<dd> <pre> SYNOPSIS:
 # void ctan();
 # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;ctan;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
 DESCRIPTION:
 If
     z = x + iy,
 then
           sin 2x  +  i sinh 2y
     w  =  --------------------.
            cos 2x  +  cosh 2y
 On the real axis the denominator is zero at odd multiples
 of PI/2.  The denominator is evaluated by its Taylor
 series near these points.
    </pre> </dd> 
<dt><i>ccot</i>: Complex circular cotangent</dt> 
<dd> <pre> SYNOPSIS:
 # void ccot();
 # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;ccot;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
 DESCRIPTION:
 If
     z = x + iy,
 then
           sin 2x  -  i sinh 2y
     w  =  --------------------.
            cosh 2y  -  cos 2x
 On the real axis, the denominator has zeros at even
 multiples of PI/2.  Near these points it is evaluated
 by a Taylor series.
    </pre> </dd> 
<dt><i>casin</i>: Complex circular arc sine</dt> 
<dd> <pre> SYNOPSIS:
 # void casin();
 # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;casin;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
 DESCRIPTION:
 Inverse complex sine:
                               2
 w = -i clog( iz + csqrt( 1 - z ) ).
    </pre> </dd> 
<dt><i>cacos</i>: Complex circular arc cosine</dt> 
<dd> <pre> SYNOPSIS:
 # void cacos();
 # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;cacos;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
 DESCRIPTION:
 w = arccos z  =  PI/2 - arcsin z.
    </pre> </dd> 
<dt><i>catan</i>: Complex circular arc tangent</dt> 
<dd> <pre> SYNOPSIS:
 # void catan();
 # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;catan;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
 DESCRIPTION:
 If
     z = x + iy,
 then
          1       (    2x     )
 Re w  =  - arctan(-----------)  +  k PI
          2       (     2    2)
                  (1 - x  - y )
               ( 2         2)
          1    (x  +  (y+1) )
 Im w  =  - log(------------)
          4    ( 2         2)
               (x  +  (y-1) )
 Where k is an arbitrary integer.
    </pre> </dd> 
<dt><i>csinh</i>: Complex hyperbolic sine</dt> 
<dd> <pre>  SYNOPSIS:
  # void csinh();
  # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;csinh;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
  DESCRIPTION:
  csinh z = (cexp(z) - cexp(-z))/2
          = sinh x * cos y  +  i cosh x * sin y .
    </pre> </dd> 
<dt><i>casinh</i>: Complex inverse hyperbolic sine</dt> 
<dd> <pre>  SYNOPSIS:
  # void casinh();
  # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;casinh;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
  DESCRIPTION:
  casinh z = -i casin iz .
    </pre> </dd> 
<dt><i>ccosh</i>: Complex hyperbolic cosine</dt> 
<dd> <pre>  SYNOPSIS:
  # void ccosh();
  # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;ccosh;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
  DESCRIPTION:
  ccosh(z) = cosh x  cos y + i sinh x sin y .
    </pre> </dd> 
<dt><i>cacosh</i>: Complex inverse hyperbolic cosine</dt> 
<dd> <pre>  SYNOPSIS:
  # void cacosh();
  # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;cacosh;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
  DESCRIPTION:
  acosh z = i acos z .
    </pre> </dd> 
<dt><i>ctanh</i>: Complex hyperbolic tangent</dt> 
<dd> <pre> SYNOPSIS:
 # void ctanh();
 # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;ctanh;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
 DESCRIPTION:
 tanh z = (sinh 2x  +  i sin 2y) / (cosh 2x + cos 2y) .
    </pre> </dd> 
<dt><i>catanh</i>: Complex inverse hyperbolic tangent</dt> 
<dd> <pre>  SYNOPSIS:
  # void catanh();
  # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;catanh;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
  DESCRIPTION:
  Inverse tanh, equal to  -i catan (iz);
    </pre> </dd> 
<dt><i>cpow</i>: Complex power function</dt> 
<dd> <pre>  SYNOPSIS:
  # void cpow();
  # cmplx a, z, w;
 $a = cmplx(5, 6);    # $z = 5 + 6 i
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $a-&gt;cpow($z);
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
  DESCRIPTION:
  Raises complex A to the complex Zth power.
  Definition is per AMS55 # 4.2.8,
  analytically equivalent to cpow(a,z) = cexp(z clog(a)).
    </pre> </dd> 
<dt><i>cmplx</i>: Complex number arithmetic</dt> 
<dd> <pre> SYNOPSIS:
 # typedef struct {
 #     double r;     real part
 #     double i;     imaginary part
 #    }cmplx;
 # cmplx *a, *b, *c;
 $a = cmplx(3, 5);   # $a = 3 + 5 i
 $b = cmplx(2, 3);   # $b = 2 + 3 i
 $c = $a-&gt;cadd( $b );  #   c = a + b
 $c = $a-&gt;csub( $b );  #   c = a - b
 $c = $a-&gt;cmul( $b );  #   c = a * b
 $c = $a-&gt;cdiv( $b );  #   c = a / b
 $c = $a-&gt;cneg;        #   c = -a
 $c = $a-&gt;cmov;        #   c = a
 print $c-&gt;{r}, '  ', $c-&gt;{i};   # prints real and imaginary parts of $c
 print $c-&gt;as_string;           # prints $c as Re($c) + i Im($c)
 DESCRIPTION:
 Addition:
    c.r  =  b.r + a.r
    c.i  =  b.i + a.i
 Subtraction:
    c.r  =  b.r - a.r
    c.i  =  b.i - a.i
 Multiplication:
    c.r  =  b.r * a.r  -  b.i * a.i
    c.i  =  b.r * a.i  +  b.i * a.r
 Division:
    d    =  a.r * a.r  +  a.i * a.i
    c.r  = (b.r * a.r  + b.i * a.i)/d
    c.i  = (b.i * a.r  -  b.r * a.i)/d
    </pre> </dd> 
<dt><i>cabs</i>: Complex absolute value</dt> 
<dd> <pre> SYNOPSIS:
 # double a, cabs();
 # cmplx z;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $a = cabs( $z );
 DESCRIPTION:
 If z = x + iy
 then
       a = sqrt( x**2 + y**2 ).
 Overflow and underflow are avoided by testing the magnitudes
 of x and y before squaring.  If either is outside half of
 the floating point full scale range, both are rescaled.
    </pre> </dd> 
<dt><i>csqrt</i>: Complex square root</dt> 
<dd> <pre> SYNOPSIS:
 # void csqrt();
 # cmplx z, w;
 $z = cmplx(2, 3);    # $z = 2 + 3 i
 $w = $z-&gt;csqrt;
 print $w-&gt;{r}, '  ', $w-&gt;{i};  # prints real and imaginary parts of $w
 print $w-&gt;as_string;           # prints $w as Re($w) + i Im($w)
 DESCRIPTION:
 If z = x + iy,  r = |z|, then
                       1/2
 Im w  =  [ (r - x)/2 ]   ,
 Re w  =  y / 2 Im w.
 Note that -w is also a square root of z.  The root chosen
 is always in the upper half plane.
 Because of the potential for cancellation error in r - x,
 the result is sharpened by doing a Heron iteration
 (see sqrt.c) in complex arithmetic.
    </pre> </dd>
</dl> <h2>BUGS</h2>
<pre> Please report any to Randy Kobes &lt;randy@theoryx5.uwinnipeg.ca&gt;
</pre> <h2>SEE ALSO</h2>
<p>For the basic interface to the cephes complex number routines, see Math::Cephes. See also Math::Complex for a more extensive interface to complex number routines.</p> <h2>COPYRIGHT</h2>
<p>The C code for the Cephes Math Library is Copyright 1984, 1987, 1989, 2002 by Stephen L. Moshier, and is available at http://www.netlib.org/cephes/. Direct inquiries to 30 Frost Street, Cambridge, MA 02140.</p>
<p>The perl interface is copyright 2000, 2002 by Randy Kobes. This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
