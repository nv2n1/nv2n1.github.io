---
title: "Math::GSL::Chebyshev(3)"
name: "math-gsl-chebyshev"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-chebyshev/"
description: "Math::GSL::Chebyshev – Univariate Chebyshev Series Approximation"
---

<p>Math::GSL::Chebyshev – Univariate Chebyshev Series Approximation</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Chebyshev qw/:all/;
    my $cheb             = gsl_cheb_alloc(40);
    my $function         = sub { sin(cos($_[0])) };
    gsl_cheb_init($cheb, $function, 0, 10);
    my $x                = gsl_cheb_eval($cheb, 5.5 );
    my ($status,$y,$err) = gsl_cheb_eval_err($cheb, 7.5 );
    gsl_cheb_free($cheb);</code></pre><h2>DESCRIPTION</h2>
<ul> <li>gsl_cheb_alloc($size)  <pre>    my $cheb = gsl_cheb_alloc(50);
    </pre> <p>Allocates a new Chebyshev object with $size sample points.</p> </li> <li>gsl_cheb_free($cheb) <p>Deallocates memory associated to $cheb. Returns void.</p> </li> <li>&quot;gsl_cheb_init($cheb,$function, $lower, $upper)&quot;  <pre>    gsl_cheb_init($cheb, sub { sin(cos($_[0])) }, 0, 10 );
    </pre> <p>Initiate a Chebyshev object with a function and upper and lower bounds. Returns void.</p> </li> <li>&quot;gsl_cheb_eval($function, $value)&quot;  <pre>    my $evaluated = gsl_cheb_eval($cheb, 5 );
    </pre> <p>Returns a Perl scalar of the Chebyshev object $cheb evaluated at $value.</p> </li> <li>&quot;gsl_cheb_eval_err($cheb, $value)&quot;  <pre>    my ($status,$evaluated,$err) = gsl_cheb_eval($cheb, 5 );
    </pre> <p>Returns a list consisting of a GSL status code, the evaluate value and the estimated error of the evaluation.</p> </li> <li>&quot;gsl_cheb_eval_n &quot;</li> <li>&quot;gsl_cheb_eval_n_err &quot;</li> <li>&quot;gsl_cheb_eval_mode &quot;</li> <li>&quot;gsl_cheb_eval_mode_e &quot;</li> <li>&quot;gsl_cheb_calc_deriv($deriv,$cheb) &quot;  <pre>   my $status = gsl_cheb_calc_deriv( $deriv, $cheb );
    </pre> <p>This will calculate the derivative of $cheb and stores it in $deriv, which must be pre-allocated. Returns a GSL status code.</p> </li> <li>&quot;gsl_cheb_calc_integ($integ,$cheb) &quot;  <pre>   my $status = gsl_cheb_calc_integ( $deriv, $cheb );
    </pre> <p>This will calculate the derivative of $cheb and stores it in $deriv, which must be pre-allocated. Returns a GSL status code.</p> </li>
</ul>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
