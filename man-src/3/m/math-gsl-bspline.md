---
title: "Math::GSL::BSpline(3)"
name: "math-gsl-bspline"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-bspline/"
description: "Math::GSL::BSpline – Functions for the computation of smoothing basis splines"
---

<p>Math::GSL::BSpline – Functions for the computation of smoothing basis splines</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::BSpline qw/:all/;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>gsl_bspline_alloc($k, $nbreak)</dt> 
<dd>This function allocates a workspace for computing B-splines of order $k. The number of breakpoints is given by $nbreak. This leads to n = $nbreak + $k - 2 basis functions. Cubic B-splines are specified by $k = 4.</dd> 
<dt>gsl_bspline_free($w)</dt> 
<dd>This function frees the memory associated with the workspace $w.</dd> 
<dt>gsl_bspline_ncoeffs($w)</dt> 
<dd>This function returns the number of B-spline coefficients given by n = nbreak + k - 2.</dd> 
<dt>gsl_bspline_order</dt> 
 
<dt>gsl_bspline_nbreak</dt> 
 
<dt>gsl_bspline_breakpoint</dt> 
 
<dt>gsl_bspline_knots($breakpts, $w)</dt> 
<dd>This function computes the knots associated with the given breakpoints inside the vector $breakpts and stores them internally in $w-&gt;{knots}.</dd> 
<dt>gsl_bspline_knots_uniform($a, $b, $w)</dt> 
<dd>This function assumes uniformly spaced breakpoints on [$a,$b] and constructs the corresponding knot vector using the previously specified nbreak parameter. The knots are stored in $w-&gt;{knots}.</dd> 
<dt>gsl_bspline_eval($x, $B, $w)</dt> 
<dd>This function evaluates all B-spline basis functions at the position $x and stores them in the vector $B, so that the ith element of $B is B_i($x). $B must be of length n = $nbreak + $k - 2. This value may also be obtained by calling gsl_bspline_ncoeffs. It is far more efficient to compute all of the basis functions at once than to compute them individually, due to the nature of the defining recurrence relation. <p>For more information on the functions, we refer you to the GSL official documentation: http://www.gnu.org/software/gsl/manual/html_node/</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Coming soon.</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
