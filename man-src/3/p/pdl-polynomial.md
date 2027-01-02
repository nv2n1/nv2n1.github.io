---
title: "PDL::Polynomial(3)"
name: "pdl-polynomial"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-polynomial/"
description: "PDL::Fit::Polynomial – routines for fitting with polynomials"
---

<p>PDL::Fit::Polynomial – routines for fitting with polynomials</p> <h2>DESCRIPTION</h2>
<p>This module contains routines for doing simple polynomial fits to data</p> <h2>SYNOPSIS</h2>
<pre><code>  $x = sequence(20)-10;
  $coeff_orig = cdouble(30,-2,3,-2); # order used in this module
  $y = 30-2*$x+3*$x**2-2*$x**3; # or: $y = polyval($coeff_orig-&gt;slice("-1:0"), $x-&gt;r2C);
  $y += ($x-&gt;grandom - 0.5) * 100;
  ($yfit, $coeff) = fitpoly1d($x,$y,4);
  use PDL::Graphics::Simple;
  $w = pgswin();
  $xi = zeroes(100)-&gt;xlinvals(-10,9);
  $yi = polyval($coeff-&gt;r2C-&gt;slice("-1:0"), $xi-&gt;r2C);
  $w-&gt;plot(with=&gt;'points',$x,$y,
    with=&gt;'points',$x,$yfit, with=&gt;'line',$xi,$yi);
  $yfit = fitpoly1d $data,2; # Least-squares line fit
  ($yfit, $coeffs) = fitpoly1d $x, $y, 4; # Fit a cubic</code></pre><h2>FUNCTIONS</h2> <h3>fitpoly1d</h3>
<p>Fit 1D polynomials to data using min chi^2 (least squares)</p>

<pre> Usage: ($yfit, [$coeffs]) = fitpoly1d [$xdata], $data, $order, [Options...]
</pre>

<pre>  Signature: (x(n); y(n); [o]yfit(n); [o]coeffs(order))
</pre>
<p>Uses a standard matrix inversion method to do a least squares/min chi^2 polynomial fit to data. Order=2 is a linear fit (two parameters).</p>
<p>Returns the fitted data and optionally the coefficients (in ascending order of degree, unlike &quot;polyval&quot; in PDL::Math).</p>
<p>One can broadcast over extra dimensions to do multiple fits (except the order can not be broadcasted over - i.e. it must be one fixed scalar number like &quot;4&quot;).</p>
<p>The data is normalised internally to avoid overflows (using the mean of the abs value) which are common in large polynomial series but the returned fit, coeffs are in unnormalised units.</p>

<pre>  $yfit = fitpoly1d $data,2; # Least-squares line fit
  ($yfit, $coeffs) = fitpoly1d $x, $y, 4; # Fit a cubic
  
  $fitimage = fitpoly1d $image,3  # Fit a quadratic to each row of an image
  
  $myfit = fitpoly1d $line, 2, {Weights =&gt; $w}; # Weighted fit
</pre>

<pre>  Options:
     Weights    Weights to use in fit, e.g. 1/$sigma**2 (default=1)
</pre> <h2>BUGS</h2>
<p>May not work too well for data with large dynamic range.</p> <h2>SEE ALSO</h2>
<p>&quot;polyfit&quot; in PDL::Slatec</p> <h2>AUTHOR</h2>
<p>This file copyright (C) 1999, Karl Glazebrook (kgb@aaoepp.aao.gov.au). All rights reserved. There is no warranty. You are allowed to redistribute this software documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
