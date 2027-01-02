---
title: "Math::GSL(3)"
name: "math-gsl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl/"
description: "Math::GSL – Perl interface to the GNU Scientific Library (GSL)"
---

<p>Math::GSL – Perl interface to the GNU Scientific Library (GSL)</p> <h2>VERSION</h2>
<p>Version 0.49</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Matrix;
    my $matrix = Math::GSL::Matrix-&gt;new(5,5);   # 5x5 zero matrix
    # note that columns and rows are zero-based
    $matrix-&gt;set_col(0, [1..5])                 # set *first* column to 1,2,3,4,5
           -&gt;set_row(2, [5..9]);                # set *third* column to 5,6,7,8,9
    my @matrix = $matrix-&gt;as_list;              # matrix as Perl list
    my $gsl_matrix = $matrix-&gt;raw;              # underlying GSL object
    use Math::GSL::RNG;
    my $rng = Math::GSL::RNG-&gt;new;
    my @random_numbers = $rng-&gt;get(1000);
    use Math::GSL::Deriv qw/:all/;
    my $function = sub { my $x=shift; sin($x**2) };
    my ($status,$val,$err) = gsl_deriv_central($function, 5, 0.01 );
    use Math::GSL qw/gsl_version/;
    # get a version object for the version of the underlying GSL library,
    # which will stringify to a version number
    my $gsl_version = gsl_version();</code></pre><p>Each GSL subsystem has its own module. For example, the random number generator subsystem is Math::GSL::RNG. Many subsystems have a more Perlish and object-oriented frontend which can be used, as the above example shows. The raw GSL object is useful for using the low-level GSL functions, which in the case of the Matrix subsystem, would be of the form gsl_matrix_* . Each module has further documentation about the low-level C functions as well as using the more intuitive (but slightly slower) object-oriented interface.</p><h2>SUBSYSTEMS</h2>
<p>Math::GSL::BLAS - Linear Algebra Functions</p>
<p>Math::GSL::BSpline - BSplines</p>
<p>Math::GSL::CBLAS - Linear Algebra Functions</p>
<p>Math::GSL::CDF - Cumulative Distribution Functions</p>
<p>Math::GSL::Chebyshev - Chebyshev Polynomials</p>
<p>Math::GSL::Combination - Combinatoric Functions</p>
<p>Math::GSL::Complex - Complex Numbers</p>
<p>Math::GSL::Const - Various Constants</p>
<p>Math::GSL::DHT - Discrete Hankel Transforms</p>
<p>Math::GSL::Deriv - Numerical Derivative</p>
<p>Math::GSL::Eigen - Eigenvalues and Eigenvectors</p>
<p>Math::GSL::Errno - Error Handling</p>
<p>Math::GSL::FFT - Fast Fourier Transform</p>
<p>Math::GSL::Fit - Curve Fitting</p>
<p>Math::GSL::Heapsort - Sorting Heaps</p>
<p>Math::GSL::Histogram - Histograms</p>
<p>Math::GSL::Histogram2D - 2D Histograms</p>
<p>Math::GSL::Integration - Numerical Integration</p>
<p>Math::GSL::Interp - Interpolation</p>
<p>Math::GSL::Linalg - Linear Algebra</p>
<p>Math::GSL::Machine - Machine Specific Information</p>
<p>Math::GSL::Matrix - NxM Matrices</p>
<p>Math::GSL::Min - Minimization</p>
<p>Math::GSL::Monte - Monte Carlo Integrations</p>
<p>Math::GSL::Multifit - Multivariable Fitting</p>
<p>Math::GSL::Multimin - Multivariable Minimization</p>
<p>Math::GSL::Multiroots - Muiltvariable Root Finding</p>
<p>Math::GSL::NTuple - N Tuples</p>
<p>Math::GSL::ODEIV - Ordinary Differential Equation Solvers (Initial Value Problems)</p>
<p>Math::GSL::Permutation - Permutations</p>
<p>Math::GSL::Poly - Polynmials</p>
<p>Math::GSL::PowInt - Integer Power Functions</p>
<p>Math::GSL::QRNG - Quasi-Random Number Generators</p>
<p>Math::GSL::RNG - Random Number Generators</p>
<p>Math::GSL::Randist - Random Number Distributions</p>
<p>Math::GSL::Roots - Root Finding Algorithms</p>
<p>Math::GSL::Rstat - Running Statistics</p>
<p>Math::GSL::SF - Special Functions</p>
<p>Math::GSL::Siman - Simulated Annealing</p>
<p>Math::GSL::Sort - Sorting</p>
<p>Math::GSL::SparseMatrix - Sparse Matrices</p>
<p>Math::GSL::Spline - Splines</p>
<p>Math::GSL::Statistics - Statistics Functions</p>
<p>Math::GSL::Sum - Summation</p>
<p>Math::GSL::Sys - System utility functions</p>
<p>Math::GSL::Vector - N-dimensional Vectors</p>
<p>Math::GSL::Wavelet - Basic Wavelets</p>
<p>Math::GSL::Wavelet2D - 2D Wavelets</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto, &quot;&lt;jonathan@leto.net&gt;&quot; and Thierry Moisan &quot;&lt;thierry.moisan@gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>This software is still in active development, we appreciate your detailed bug reports and documentation patches. Please report any bugs or feature requests to &lt;https://github.com/hakonhagland/perl-math-gsl/issues&gt;.</p> <h2>DEVELOPMENT</h2>
<p>If you would like the help develop Math::GSL, visit us on Github &lt;https://github.com/hakonhagland/perl-math-gsl/issues&gt; and fork, send Pull Requests and/or create issues.</p>
<p>To view the latest source code online, go to &lt;https://github.com/hakonhagland/perl-math-gsl&gt;.</p> <h2>DEDICATION</h2>
<p>This Perl module is dedicated in memory of Nick Ing-Simmons.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto, Thierry Moisan all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
