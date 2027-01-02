---
title: "Math::GSL::Integration(3)"
name: "math-gsl-integration"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-integration/"
description: "Math::GSL::Integration – Routines for performing numerical integration (quadrature) of a function in one dimension"
---

<p>Math::GSL::Integration – Routines for performing numerical integration (quadrature) of a function in one dimension</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Integration qw /:all/;
    my $function = sub { $_[0]**2 } ;
    my ($lower, $upper ) = (0,1);
    my ($relerr,$abserr) = (0,1e-7);
    my ($status, $result, $abserr, $num_evals) = gsl_integration_qng ( $function,
                                                    $lower, $upper, $relerr, $abserr
                                                 );</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to numerically integrate a Perl subroutine. Depending on the properties of your function (singularities, smoothness) and the type of integration range (finite, infinite, semi-infinite), you will need to choose a quadrature routine that fits your needs.</p>
<ul> <li>gsl_integration_workspace_alloc($n) <p>This function allocates a workspace sufficient to hold $n double precision intervals, their integration results and error estimates.</p> </li> <li>gsl_integration_workspace_free($w)  <pre> This function frees the memory associated with the workspace $w.
    </pre> </li> <li>&quot;gsl_integration_qaws_table_alloc($alpha, $beta, $mu, $nu)&quot;  <pre> This function allocates space for a gsl_integration_qaws_table struct
 describing a singular weight function W(x) with the parameters ($alpha, $beta,
 $mu, $nu), W(x) = (x-a)^alpha (b-x)^beta log^mu (x-a) log^nu (b-x) where
 $alpha &gt; -1, $beta &gt; -1, and $mu = 0, 1, $nu = 0, 1. The weight function can
 take four different forms depending on the values of $mu and $nu,
              W(x) = (x-a)^alpha (b-x)^beta                   (mu = 0, nu = 0)
              W(x) = (x-a)^alpha (b-x)^beta log(x-a)          (mu = 1, nu = 0)
              W(x) = (x-a)^alpha (b-x)^beta log(b-x)          (mu = 0, nu = 1)
              W(x) = (x-a)^alpha (b-x)^beta log(x-a) log(b-x) (mu = 1, nu = 1)
    </pre> <p>The singular points (a,b) do not have to be specified until the integral is computed, where they are the endpoints of the integration range. The function returns a pointer to the newly allocated table gsl_integration_qaws_table if no errors were detected, and 0 in the case of error.</p> </li> <li>&quot;gsl_integration_qaws_table_set($t, $alpha, $beta, $mu, $nu)&quot;  <pre> This function modifies the parameters ($alpha, $beta, $mu, $nu) of an existing
 gsl_integration_qaws_table struct $t.
    </pre> </li> <li>gsl_integration_qaws_table_free($t)  <pre> This function frees all the memory associated with the
 gsl_integration_qaws_table struct $t.
    </pre> </li> <li>&quot;gsl_integration_qawo_table_alloc($omega, $L, $sine, $n)&quot;</li> <li>&quot;gsl_integration_qawo_table_set($t, $omega, $L, $sine, $n)&quot;  <pre> This function changes the parameters omega, L and sine of the existing
 workspace $t.
    </pre> </li> <li>&quot;gsl_integration_qawo_table_set_length($t, $L)&quot;  <pre> This function allows the length parameter $L of the workspace $t to be
 changed.
    </pre> </li> <li>gsl_integration_qawo_table_free($t)  <pre> This function frees all the memory associated with the workspace $t.
    </pre> </li> <li>&quot;gsl_integration_qk15($function,$a,$b,$resabs,$resasc) &quot;</li> <li>&quot;gsl_integration_qk21($function,$a,$b,$resabs,$resasc) &quot;</li> <li>&quot;gsl_integration_qk31($function,$a,$b,$resabs,$resasc) &quot;</li> <li>&quot;gsl_integration_qk41($function,$a,$b,$resabs,$resasc) &quot;</li> <li>&quot;gsl_integration_qk51($function,$a,$b,$resabs,$resasc) &quot;</li> <li>&quot;gsl_integration_qk61($function,$a,$b,$resabs,$resasc) &quot;</li> <li>&quot;gsl_integration_qcheb($function, $a, $b, $cheb12, $cheb24) &quot;</li> <li>&quot;gsl_integration_qk &quot;</li> <li>&quot;gsl_integration_qng($function,$a,$b,$epsabs,$epsrel,$num_evals) &quot; <p>This routine QNG (Quadrature Non-Adaptive Gaussian) is inexpensive is the sense that it will evaluate the function much fewer times than the adaptive routines. Because of this it does not need any workspaces, so it is also more memory efficient. It should be perfectly fine for well-behaved functions (smooth and nonsingular), but will not be able to get the required accuracy or may not converge for more complicated functions.</p> </li> <li>&quot;gsl_integration_qag($function,$a,$b,$epsabs,$epsrel,$limit,$key,$workspace) &quot; <p>This routine QAG (Quadrature Adaptive Gaussian) ...</p> </li> <li>&quot;gsl_integration_qagi($function,$epsabs,$epsrel,$limit,$workspace) &quot;</li> <li>&quot;gsl_integration_qagiu($function,$a,$epsabs,$epsrel,$limit,$workspace) &quot;</li> <li>&quot;gsl_integration_qagil($function,$b,$epsabs,$epsrel,$limit,$workspace) &quot;</li> <li>&quot;gsl_integration_qags($func,$a,$b,$epsabs,$epsrel,$limit,$workspace)&quot;  <pre>    ($status, $result, $abserr) = gsl_integration_qags (
                            sub { 1/$_[0]} ,
                            1, 10, 0, 1e-7, 1000,
                            $workspace,
                        );
 This function applies the Gauss-Kronrod 21-point integration rule
 adaptively until an estimate of the integral of $func over ($a,$b) is
 achieved within the desired absolute and relative error limits,
 $epsabs and $epsrel.
    </pre> </li> <li>&quot;gsl_integration_qagp($function, $pts, $npts, $epsbs, $epsrel, $limit, $workspace) &quot;</li> <li>&quot;gsl_integration_qawc($function, $a, $b, $c, $epsabs, $epsrel, $limit, $workspace) &quot;</li> <li>&quot;gsl_integration_qaws($function, $a, $b, $qaws_table, $epsabs, $epsrel, $limit, $workspace) &quot;</li> <li>&quot;gsl_integration_qawo($function, $a, $epsabs, $epsrel, $limit, $workspace, $qawo_table) &quot;</li> <li>&quot;gsl_integration_qawf($function, $a, $epsabs, $limit, $workspace, $cycle_workspace, $qawo_table) &quot;</li>
</ul>
<p>This module also includes the following constants :</p>
<ul> <li>$GSL_INTEG_COSINE</li> <li>$GSL_INTEG_SINE</li> <li>$GSL_INTEG_GAUSS15</li> <li>$GSL_INTEG_GAUSS21</li> <li>$GSL_INTEG_GAUSS31</li> <li>$GSL_INTEG_GAUSS41</li> <li>$GSL_INTEG_GAUSS51</li> <li>$GSL_INTEG_GAUSS61</li>
</ul>
<p>The following error constants are part of the Math::GSL::Errno module and can be returned by the gsl_integration_* functions :</p>
<ul> <li>$GSL_EMAXITER <p>Maximum number of subdivisions was exceeded.</p> </li> <li>$GSL_EROUND <p>Cannot reach tolerance because of roundoff error, or roundoff error was detected in the extrapolation table.</p> </li> <li>GSL_ESING <p>A non-integrable singularity or other bad integrand behavior was found in the integration interval.</p> </li> <li>GSL_EDIVERGE <p>The integral is divergent, or too slowly convergent to be integrated numerically.</p> </li>
</ul> <h2>MORE INFO</h2>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
