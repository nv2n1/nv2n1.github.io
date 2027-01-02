---
title: "Math::GSL::Complex(3)"
name: "math-gsl-complex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-complex/"
description: "Math::GSL::Complex – Complex Numbers"
---

<h3><b>copy()</b></h3>
<p>Returns a copy of the Complex number, which resides at a different location in memory.</p>

<pre>    my $z    = Math::GSL::Complex-&gt;new([10,5]);
    my $copy = $z-&gt;copy;
</pre> <h2>NAME</h2>
<p>Math::GSL::Complex - Complex Numbers</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Complex qw/:all/;
    my $complex = Math::GSL::Complex-&gt;new([3,2]); # creates a complex number 3+2*i
    my $real = $complex-&gt;real;                    # returns the real part
    my $imag = $complex-&gt;imag;                    # returns the imaginary part
    $complex-&gt;gsl_set_real(5);                    # changes the real part to 5
    $complex-&gt;gsl_set_imag(4);                    # changes the imaginary part to 4
    $complex-&gt;gsl_set_complex(7,6);               # changes it to 7 + 6*i
    ($real, $imag) = $complex-&gt;parts;             # get both at once</code></pre><h2>DESCRIPTION</h2>
<p>Here is a list of all the functions included in this module :</p>
<dl> 
<dt>gsl_complex_arg($z)</dt> 
<dd>Return the argument of the complex number $z</dd> 
<dt>gsl_complex_abs($z)</dt> 
<dd>Return |$z|, the magnitude of the complex number $z</dd> 
<dt>&quot;gsl_complex_rect($x,$y)&quot;</dt> 
<dd>Create a complex number in cartesian form $x + $y*i</dd> 
<dt>&quot;gsl_complex_polar($r,$theta)&quot;</dt> 
<dd>Create a complex number in polar form $r*exp(i*$theta)</dd> 
<dt>gsl_complex_abs2($z)</dt> 
<dd>Return |$z|^2, the squared magnitude of the complex number $z</dd> 
<dt>gsl_complex_logabs($z)</dt> 
<dd>Return log(|$z|), the natural logarithm of the magnitude of the complex number $z</dd> 
<dt>&quot;gsl_complex_add($c1, $c2)&quot;</dt> 
<dd>Return a complex number which is the sum of the complex numbers $c1 and $c2</dd> 
<dt>&quot;gsl_complex_sub($c1, $c2)&quot;</dt> 
<dd>Return a complex number which is the difference between $c1 and $c2 ($c1 - $c2)</dd> 
<dt>&quot;gsl_complex_mul($c1, $c2)&quot;</dt> 
<dd>Return a complex number which is the product of the complex numbers $c1 and $c2</dd> 
<dt>&quot;gsl_complex_div($c1, $c2)&quot;</dt> 
<dd>Return a complex number which is the quotient of the complex numbers $c1 and $c2 ($c1 / $c2)</dd> 
<dt>&quot;gsl_complex_add_real($c, $x)&quot;</dt> 
<dd>Return the sum of the complex number $c and the real number $x</dd> 
<dt>&quot;gsl_complex_sub_real($c, $x)&quot;</dt> 
<dd>Return the difference of the complex number $c and the real number $x</dd> 
<dt>&quot;gsl_complex_mul_real($c, $x)&quot;</dt> 
<dd>Return the product of the complex number $c and the real number $x</dd> 
<dt>&quot;gsl_complex_div_real($c, $x)&quot;</dt> 
<dd>Return the quotient of the complex number $c and the real number $x</dd> 
<dt>&quot;gsl_complex_add_imag($c, $y)&quot;</dt> 
<dd>Return sum of the complex number $c and the imaginary number i*$x</dd> 
<dt>&quot;gsl_complex_sub_imag($c, $y)&quot;</dt> 
<dd>Return the diffrence of the complex number $c and the imaginary number i*$x</dd> 
<dt>&quot;gsl_complex_mul_imag($c, $y)&quot;</dt> 
<dd>Return the product of the complex number $c and the imaginary number i*$x</dd> 
<dt>&quot;gsl_complex_div_imag($c, $y)&quot;</dt> 
<dd>Return the quotient of the complex number $c and the imaginary number i*$x</dd> 
<dt>gsl_complex_conjugate($c)</dt> 
<dd>Return the conjugate of the of the complex number $c (x - i*y)</dd> 
<dt>gsl_complex_inverse($c)</dt> 
<dd>Return the inverse, or reciprocal of the complex number $c (1/$c)</dd> 
<dt>gsl_complex_negative($c)</dt> 
<dd>Return the negative of the complex number $c (-x -i*y)</dd> 
<dt>gsl_complex_sqrt($c)</dt> 
<dd>Return the square root of the complex number $c</dd> 
<dt>gsl_complex_sqrt_real($x)</dt> 
<dd>Return the complex square root of the real number $x, where $x may be negative</dd> 
<dt>&quot;gsl_complex_pow($c1, $c2)&quot;</dt> 
<dd>Return the complex number $c1 raised to the complex power $c2</dd> 
<dt>&quot;gsl_complex_pow_real($c, $x)&quot;</dt> 
<dd>Return the complex number raised to the real power $x</dd> 
<dt>gsl_complex_exp($c)</dt> 
<dd>Return the complex exponential of the complex number $c</dd> 
<dt>gsl_complex_log($c)</dt> 
<dd>Return the complex natural logarithm (base e) of the complex number $c</dd> 
<dt>gsl_complex_log10($c)</dt> 
<dd>Return the complex base-10 logarithm of the complex number $c</dd> 
<dt>&quot;gsl_complex_log_b($c, $b)&quot;</dt> 
<dd>Return the complex base-$b of the complex number $c</dd> 
<dt>gsl_complex_sin($c)</dt> 
<dd>Return the complex sine of the complex number $c</dd> 
<dt>gsl_complex_cos($c)</dt> 
<dd>Return the complex cosine of the complex number $c</dd> 
<dt>gsl_complex_sec($c)</dt> 
<dd>Return the complex secant of the complex number $c</dd> 
<dt>gsl_complex_csc($c)</dt> 
<dd>Return the complex cosecant of the complex number $c</dd> 
<dt>gsl_complex_tan($c)</dt> 
<dd>Return the complex tangent of the complex number $c</dd> 
<dt>gsl_complex_cot($c)</dt> 
<dd>Return the complex cotangent of the complex number $c</dd> 
<dt>gsl_complex_arcsin($c)</dt> 
<dd>Return the complex arcsine of the complex number $c</dd> 
<dt>gsl_complex_arcsin_real($x)</dt> 
<dd>Return the complex arcsine of the real number $x</dd> 
<dt>gsl_complex_arccos($c)</dt> 
<dd>Return the complex arccosine of the complex number $c</dd> 
<dt>gsl_complex_arccos_real($x)</dt> 
<dd>Return the complex arccosine of the real number $x</dd> 
<dt>gsl_complex_arcsec($c)</dt> 
<dd>Return the complex arcsecant of the complex number $c</dd> 
<dt>gsl_complex_arcsec_real($x)</dt> 
<dd>Return the complex arcsecant of the real number $x</dd> 
<dt>gsl_complex_arccsc($c)</dt> 
<dd>Return the complex arccosecant of the complex number $c</dd> 
<dt>gsl_complex_arccsc_real($x)</dt> 
<dd>Return the complex arccosecant of the real number $x</dd> 
<dt>gsl_complex_arctan($c)</dt> 
<dd>Return the complex arctangent of the complex number $c</dd> 
<dt>gsl_complex_arccot($c)</dt> 
<dd>Return the complex arccotangent of the complex number $c</dd> 
<dt>gsl_complex_sinh($c)</dt> 
<dd>Return the complex hyperbolic sine of the complex number $c</dd> 
<dt>gsl_complex_cosh($c)</dt> 
<dd>Return the complex hyperbolic cosine of the complex number $cy</dd> 
<dt>gsl_complex_sech($c)</dt> 
<dd>Return the complex hyperbolic secant of the complex number $c</dd> 
<dt>gsl_complex_csch($c)</dt> 
<dd>Return the complex hyperbolic cosecant of the complex number $c</dd> 
<dt>gsl_complex_tanh($c)</dt> 
<dd>Return the complex hyperbolic tangent of the complex number $c</dd> 
<dt>gsl_complex_coth($c)</dt> 
<dd>Return the complex hyperbolic cotangent of the complex number $c</dd> 
<dt>gsl_complex_arcsinh($c)</dt> 
<dd>Return the complex hyperbolic arcsine of the complex number $c</dd> 
<dt>gsl_complex_arccosh($c)</dt> 
<dd>Return the complex hyperbolic arccosine of the complex number $c</dd> 
<dt>gsl_complex_arccosh_real($x)</dt> 
<dd>Return the complex hyperbolic arccosine of the real number $x</dd> 
<dt>gsl_complex_arcsech($c)</dt> 
<dd>Return the complex hyperbolic arcsecant of the complex number $c</dd> 
<dt>gsl_complex_arccsch($c)</dt> 
<dd>Return the complex hyperbolic arccosecant of the complex number $c</dd> 
<dt>gsl_complex_arctanh($c)</dt> 
<dd>Return the complex hyperbolic arctangent of the complex number $c</dd> 
<dt>gsl_complex_arctanh_real($x)</dt> 
<dd>Return the complex hyperbolic arctangent of the real number $x</dd> 
<dt>gsl_complex_arccoth($c)</dt> 
<dd>Return the complex hyperbolic arccotangent of the complex number $c</dd> 
<dt>gsl_real($z)</dt> 
<dd>Return the real part of $z</dd> 
<dt>gsl_imag($z)</dt> 
<dd>Return the imaginary part of $z</dd> 
<dt>gsl_parts($z)</dt> 
<dd>Return a list of the real and imaginary parts of $z</dd> 
<dt>&quot;gsl_set_real($z, $x)&quot;</dt> 
<dd>Sets the real part of $z to $x</dd> 
<dt>&quot;gsl_set_imag($z, $y)&quot;</dt> 
<dd>Sets the imaginary part of $z to $y</dd> 
<dt>&quot;gsl_set_complex($z, $x, $h)&quot;</dt> 
<dd>Sets the real part of $z to $x and the imaginary part to $y</dd>
</dl> <h2>EXAMPLES</h2>
<p>This code defines $z as 6 + 4*i, takes the complex conjugate of that number, then prints it out.</p>

<pre>    my $z = gsl_complex_rect(6,4);
    my $y = gsl_complex_conjugate($z);
    my ($real, $imag) = gsl_parts($y);
    print &quot;z = $real + $imag*i\n&quot;;
</pre>
<p>This code defines $z as 5 + 3*i, multiplies it by 2 and then prints it out.</p>

<pre>    my $x = gsl_complex_rect(5,3);
    my $z = gsl_complex_mul_real($x, 2);
    my $real = gsl_real($z);
    my $imag = gsl_imag($z);
    print &quot;Re(\$z) = $real\n&quot;;
</pre> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
