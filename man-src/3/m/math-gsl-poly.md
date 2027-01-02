---
title: "Math::GSL::Poly(3)"
name: "math-gsl-poly"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-poly/"
description: "Math::GSL::Poly – Solve and evaluate polynomials"
---

<p>Math::GSL::Poly – Solve and evaluate polynomials</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Poly qw/:all/;
    my ($a,$b,$c) = (1,6,9);
    my ($x0, $x1) = (0,0);
    my $num_roots = gsl_poly_solve_quadratic( $a, $b, $c, \$x0, \$x1);
    print "${a}*x**2 + ${b}*x + $c contains $num_roots roots which are $x0 and $x1. \n";</code></pre><h2>DESCRIPTION</h2>
<p>Here is a list of all the functions included in this module :</p>
<ul> <li>gsl_poly_eval(@values, $length, $x) <p>This function evaluates a polynomial with real coefficients for the real variable $x. $length is the number of elements inside @values. The function returns a complex number.</p> </li> <li>gsl_poly_complex_eval(@values, $length, $z) <p>This function evaluates a polynomial with real coefficients for the complex variable $z. $length is the number of elements inside @valuesi. The function returns a complex number.</p> </li> <li>gsl_complex_poly_complex_eval(@values, $length, $z) <p>This function evaluates a polynomial with real coefficients for the complex variable $z. $length is the number of elements inside @values. $length is the number of elements inside @values. The function returns a complex number.</p> </li> <li>gsl_poly_dd_init</li> <li>gsl_poly_dd_eval</li> <li>gsl_poly_dd_taylor</li> <li>gsl_poly_solve_quadratic( $a, $b, $c, \$x0, \$x1) <p>Find the real roots of the quadratic equation $a*x**2+$b*x+$c = 0, return the number of real root (either zero, one or two) and the real roots are returned by $x0, $x1 and $x2 which are deferenced.</p> </li> <li>gsl_poly_complex_solve_quadratic</li> <li>gsl_poly_solve_cubic($a, $b, $c, \$x0, \$x1, \$x2) <p>find the real roots of the cubic equation x**3+$a*x**2+$b*x+$c = 0, return the number of real root (either one or three) and the real roots are returned by $x0, $x1 and $x2 which are deferenced.</p> </li> <li>gsl_poly_complex_solve_cubic</li> <li>gsl_poly_complex_workspace_alloc($n) <p>This function allocates space for a gsl_poly_complex_workspace struct and a workspace suitable for solving a polynomial with $n coefficients using the routine gsl_poly_complex_solve.</p> </li> <li>gsl_poly_complex_workspace_free($w) <p>This function frees all the memory associated with the workspace $w.</p> </li> <li><b>gsl_poly_complex_solve()</b></li>
</ul>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
