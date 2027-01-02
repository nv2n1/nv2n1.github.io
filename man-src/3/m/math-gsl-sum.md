---
title: "Math::GSL::Sum(3)"
name: "math-gsl-sum"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-sum/"
description: "Math::GSL::Sum – Sum series with the Levin u-transform"
---

<p>Math::GSL::Sum – Sum series with the Levin u-transform</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Sum qw/:all/;
    my $w = gsl_sum_levin_u_alloc(5);
    $values = [8,2,3,4,6];
    my ($status, $sum_accel, $abserr) = gsl_sum_levin_u_accel($values, 5, $w);
    gsl_sum_levin_u_free($w);
    my $w2 = gsl_sum_levin_utrunc_alloc(5);
    my ($status2, $sum_accel2, $abserr_trunc) = gsl_sum_levin_utrunc_accel($values, 5, $w2);
    gsl_sum_levin_utrunc_free($w);</code></pre><h2>DESCRIPTION</h2>
<p>These functions accelerate the convergence of a series using the Levin u-transform.</p>
<ul> <li>gsl_sum_levin_u_alloc($n) <p>This function allocates a workspace for a Levin u-transform of $n terms.</p> </li> <li>gsl_sum_levin_u_free($w) <p>- This function frees the memory associated with the workspace $w.</p> </li> <li>gsl_sum_levin_u_accel($array, $array_size, $w) <p>This function takes the terms of a series in the array reference $array of size $array_size and computes the extrapolated limit of the series using a Levin u-transform. Additional working space must be provided in $w. The function returns multiple values in this order : 0 if the operation succeeded, 1 otherwise, the extrapolated sum and an estimate of the absolute error. The actual term-by-term sum is returned in $w-&gt;{sum_plain}. The algorithm calculates the truncation error (the difference between two successive extrapolations) and round-off error (propagated from the individual terms) to choose an optimal number of terms for the extrapolation. All the terms of the series passed in through array should be non-zero.</p> </li> <li>gsl_sum_levin_u_minmax</li> <li>gsl_sum_levin_u_step</li> <li>gsl_sum_levin_utrunc_alloc($n) <p>This function allocates a workspace for a Levin u-transform of $n terms, without error estimation.</p> </li> <li>gsl_sum_levin_utrunc_free($w) <p>This function frees the memory associated with the workspace $w.</p> </li> <li>gsl_sum_levin_utrunc_accel($array, $array_size, $w) <p>This function takes the terms of a series in the array reference $array of size $array_size and computes the extrapolated limit of the series using a Levin u-transform. Additional working space must be provided in $w. The function returns multiple values in this order : 0 if the operation succeeded, 1 otherwise, the extrapolated sum and an estimate of the error. The actual term-by-term sum is returned in $w-&gt;{sum_plain}. The algorithm terminates when the difference between two successive extrapolations reaches a minimum or is sufficiently small. To improve the reliability of the algorithm the extrapolated values are replaced by moving averages when calculating the truncation error, smoothing out any fluctuations.</p> </li> <li>gsl_sum_levin_utrunc_minmax</li> <li>gsl_sum_levin_utrunc_step</li>
</ul> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
