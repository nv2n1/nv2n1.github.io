---
title: "Math::GSL::Deriv(3)"
name: "math-gsl-deriv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-deriv/"
description: "Math::GSL::Deriv – Numerical Derivatives"
---

<p>Math::GSL::Deriv – Numerical Derivatives</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Deriv qw/:all/;
    use Math::GSL::Errno qw/:all/;
    my ($x, $h) = (1.5, 0.01);
    my ($status, $val,$err) = gsl_deriv_central ( sub {  sin($_[0]) }, $x, $h);
    my $res = abs($val - cos($x));
    if ($status == $GSL_SUCCESS) {
        printf "deriv(sin((%g)) = %.18g, max error=%.18g\n", $x, $val, $err;
        printf "       cos(%g)) = %.18g, residue=  %.18g\n"  , $x, cos($x), $res;
    } else {
        my $gsl_error = gsl_strerror($status);
        print "Numerical Derivative FAILED, reason:\n $gsl_error\n\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to take the numerical derivative of a Perl subroutine. To find a numerical derivative you must also specify a point to evaluate the derivative and a &quot;step size&quot;. The step size is a knob that you can turn to get a more finely or coarse grained approximation. As the step size $h goes to zero, the formal definition of a derivative is reached, but in practive you must choose a reasonable step size to get a reasonable answer. Usually something in the range of 1/10 to 1/10000 is sufficient.</p>
<p>So long as your function returns a single scalar value, you can differentiate as complicated a function as your heart desires.</p>
<ul> <li>&quot;gsl_deriv_central($function, $x, $h)&quot;  <pre>    use Math::GSL::Deriv qw/gsl_deriv_central/;
    my ($x, $h) = (1.5, 0.01);
    sub func { my $x=shift; $x**4 - 15 * $x + sqrt($x) };
    my ($status, $val,$err) = gsl_deriv_central ( \&amp;func , $x, $h);
    </pre> <p>This method approximates the central difference of the subroutine reference $function, evaluated at $x, with &quot;step size&quot; $h. This means that the function is evaluated at $x-$h and $x+h.</p> </li> <li>&quot;gsl_deriv_backward($function, $x, $h)&quot;  <pre>    use Math::GSL::Deriv qw/gsl_deriv_backward/;
    my ($x, $h) = (1.5, 0.01);
    sub func { my $x=shift; $x**4 - 15 * $x + sqrt($x) };
    my ($status, $val,$err) = gsl_deriv_backward ( \&amp;func , $x, $h);
    </pre> <p>This method approximates the backward difference of the subroutine reference $function, evaluated at $x, with &quot;step size&quot; $h. This means that the function is evaluated at $x-$h and $x.</p> </li> <li>&quot;gsl_deriv_forward($function, $x, $h)&quot;  <pre>    use Math::GSL::Deriv qw/gsl_deriv_forward/;
    my ($x, $h) = (1.5, 0.01);
    sub func { my $x=shift; $x**4 - 15 * $x + sqrt($x) };
    my ($status, $val,$err) = gsl_deriv_forward ( \&amp;func , $x, $h);
    </pre> <p>This method approximates the forward difference of the subroutine reference $function, evaluated at $x, with &quot;step size&quot; $h. This means that the function is evaluated at $x and $x+$h.</p> </li>
</ul>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
