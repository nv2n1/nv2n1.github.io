---
title: "Math::GSL::CDF(3)"
name: "math-gsl-cdf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-cdf/"
description: "Math::GSL::CDF – Cumulative Distribution Functions"
---

<p>Math::GSL::CDF – Cumulative Distribution Functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::CDF qw/:all/;
    my $x = gsl_cdf_gaussian_Pinv($P, $sigma);
    use Math::GSL::CDF qw/:beta/;
    print gsl_cdf_beta_P(1,2,3) . "\n";</code></pre><p>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the named distributions.</p><h2>DESCRIPTION</h2>
<p>Here is a list of all the functions included in this module :</p>
<dl> 
<dt>gsl_cdf_ugaussian_P($x)</dt> 
 
<dt>gsl_cdf_ugaussian_Q($x)</dt> 
 
<dt>gsl_cdf_ugaussian_Pinv($P)</dt> 
 
<dt>gsl_cdf_ugaussian_Qinv($Q)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the unit Gaussian distribution.</dd> 
<dt>gsl_cdf_gaussian_P($x, $sigma)</dt> 
 
<dt>gsl_cdf_gaussian_Q($x, $sigma)</dt> 
 
<dt>gsl_cdf_gaussian_Pinv($P, $sigma)</dt> 
 
<dt>gsl_cdf_gaussian_Qinv($Q, $sigma)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the Gaussian distribution with standard deviation $sigma.</dd> 
<dt>gsl_cdf_gamma_P($x, $a, $b)</dt> 
 
<dt>gsl_cdf_gamma_Q($x, $a, $b)</dt> 
 
<dt>gsl_cdf_gamma_Pinv($P, $a, $b)</dt> 
 
<dt>gsl_cdf_gamma_Qinv($Q, $a, $b)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the gamma distribution with parameters $a and $b.</dd> 
<dt>gsl_cdf_cauchy_P($x, $a)</dt> 
 
<dt>gsl_cdf_cauchy_Q($x, $a)</dt> 
 
<dt>gsl_cdf_cauchy_Pinv($P, $a)</dt> 
 
<dt>gsl_cdf_cauchy_Qinv($Q, $a)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the Cauchy distribution with scale parameter $a.</dd> 
<dt>gsl_cdf_laplace_P($x, $a)</dt> 
 
<dt>gsl_cdf_laplace_Q($x, $a)</dt> 
 
<dt>gsl_cdf_laplace_Pinv($P, $a)</dt> 
 
<dt>gsl_cdf_laplace_Qinv($Q, $a)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the Laplace distribution with width $a.</dd> 
<dt>gsl_cdf_rayleigh_P($x, $sigma)</dt> 
 
<dt>gsl_cdf_rayleigh_Q($x, $sigma)</dt> 
 
<dt>gsl_cdf_rayleigh_Pinv($P, $sigma)</dt> 
 
<dt>gsl_cdf_rayleigh_Qinv($Q, $sigma)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the Rayleigh distribution with scale parameter $sigma.</dd> 
<dt>gsl_cdf_chisq_P($x, $nu)</dt> 
 
<dt>gsl_cdf_chisq_Q($x, $nu)</dt> 
 
<dt>gsl_cdf_chisq_Pinv($P, $nu)</dt> 
 
<dt>gsl_cdf_chisq_Qinv($Q, $nu)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the chi-squared distribution with $nu degrees of freedom.</dd> 
<dt>gsl_cdf_exponential_P($x, $mu)</dt> 
 
<dt>gsl_cdf_exponential_Q($x, $mu)</dt> 
 
<dt>gsl_cdf_exponential_Pinv($P, $mu)</dt> 
 
<dt>gsl_cdf_exponential_Qinv($Q, $mu)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the Laplace distribution with width $a.</dd> 
<dt>gsl_cdf_exppow_P($x, $a, $b)</dt> 
 
<dt>gsl_cdf_exppow_Q($x, $a, $b)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) for the exponential power distribution with parameters $a and $b.</dd> 
<dt>gsl_cdf_tdist_P($x, $nu)</dt> 
 
<dt>gsl_cdf_tdist_Q($x, $nu)</dt> 
 
<dt>gsl_cdf_tdist_Pinv($P, $nu)</dt> 
 
<dt>gsl_cdf_tdist_Qinv($Q, $nu)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the t-distribution with $nu degrees of freedom.</dd> 
<dt>gsl_cdf_fdist_P($x, $nu1, $nu2)</dt> 
 
<dt>gsl_cdf_fdist_Q($x, $nu1, $nu2)</dt> 
 
<dt>gsl_cdf_fdist_Pinv($P, $nu1, $nu2)</dt> 
 
<dt>gsl_cdf_fdist_Qinv($Q, $nu1, $nu2)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the F-distribution with $nu1 and $nu2 degrees of freedom.</dd> 
<dt>gsl_cdf_beta_P($x, $a, $b)</dt> 
 
<dt>gsl_cdf_beta_Q($x, $a, $b)</dt> 
 
<dt>gsl_cdf_beta_Pinv($P, $a, $b)</dt> 
 
<dt>gsl_cdf_beta_Qinv($Q, $a, $b)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the beta distribution with parameters $a and $b.</dd> 
<dt>gsl_cdf_flat_P($x, $a, $b)</dt> 
 
<dt>gsl_cdf_flat_Q($x, $a, $b)</dt> 
 
<dt>gsl_cdf_flat_Pinv($P, $a, $b)</dt> 
 
<dt>gsl_cdf_flat_Qinv($Q, $a, $b)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for a uniform distribution from $a to $b.</dd> 
<dt>gsl_cdf_lognormal_P($x, $zeta, $sigma)</dt> 
 
<dt>gsl_cdf_lognormal_Q($x, $zeta, $sigma)</dt> 
 
<dt>gsl_cdf_lognormal_Pinv($P, $zeta, $sigma)</dt> 
 
<dt>gsl_cdf_lognormal_Qinv($Q, $zeta, $sigma)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the lognormal distribution with parameters $zeta and $sigma.</dd> 
<dt>gsl_cdf_gumbel1_P($x, $a, $b)</dt> 
 
<dt>gsl_cdf_gumbel1_Q($x, $a, $b)</dt> 
 
<dt>gsl_cdf_gumbel1_Pinv($P, $a, $b)</dt> 
 
<dt>gsl_cdf_gumbel1_Qinv($Q, $a, $b)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the Type-1 Gumbel distribution with parameters $a and $b.</dd> 
<dt>gsl_cdf_gumbel2_P($x, $a, $b)</dt> 
 
<dt>gsl_cdf_gumbel2_Q($x, $a, $b)</dt> 
 
<dt>gsl_cdf_gumbel2_Pinv($P, $a, $b)</dt> 
 
<dt>gsl_cdf_gumbel2_Qinv($Q, $a, $b)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the Type-2 Gumbel distribution with parameters $a and $b.</dd> 
<dt>gsl_cdf_weibull_P($x, $a, $b)</dt> 
 
<dt>gsl_cdf_weibull_Q($x, $a, $b)</dt> 
 
<dt>gsl_cdf_weibull_Pinv($P, $a, $b)</dt> 
 
<dt>gsl_cdf_weibull_Qinv($Q, $a, $b)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the Type-1 Gumbel distribution with parameters $a and $b.</dd> 
<dt>gsl_cdf_pareto_P($x, $a, $b)</dt> 
 
<dt>gsl_cdf_pareto_Q($x, $a, $b)</dt> 
 
<dt>gsl_cdf_pareto_Pinv($P, $a, $b)</dt> 
 
<dt>gsl_cdf_pareto_Qinv($Q, $a, $b)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the Pareto distribution with exponent $a and scale $b.</dd> 
<dt>gsl_cdf_logistic_P($x, $a)</dt> 
 
<dt>gsl_cdf_logistic_Q($x, $a)</dt> 
 
<dt>gsl_cdf_logistic_Pinv($P, $a)</dt> 
 
<dt>gsl_cdf_logistic_Qinv($Q, $a)</dt> 
<dd>These functions compute the cumulative distribution functions P(x), Q(x) and their inverses for the logistic distribution with scale parameter a.</dd> 
<dt>gsl_cdf_binomial_P($k, $p, $n)</dt> 
 
<dt>gsl_cdf_binomial_Q($k, $p, $n)</dt> 
<dd>These functions compute the cumulative distribution functions P(k), Q(k) for the binomial distribution with parameters $p and $n.</dd> 
<dt>gsl_cdf_poisson_P($k, $mu)</dt> 
 
<dt>gsl_cdf_poisson_Q($k, $mu)</dt> 
<dd>These functions compute the cumulative distribution functions P(k), Q(k) for the Poisson distribution with parameter $mu.</dd> 
<dt>gsl_cdf_geometric_P($k, $p)</dt> 
 
<dt>gsl_cdf_geometric_Q($k, $p)</dt> 
<dd>These functions compute the cumulative distribution functions P(k), Q(k) for the geometric distribution with parameter $p.</dd> 
<dt>gsl_cdf_negative_binomial_P($k, $p, $n)</dt> 
 
<dt>gsl_cdf_negative_binomial_Q($k, $p, $n)</dt> 
<dd>These functions compute the cumulative distribution functions P(k), Q(k) for the negative binomial distribution with parameters $p and $n.</dd> 
<dt>gsl_cdf_pascal_P($k, $p, $n)</dt> 
 
<dt>gsl_cdf_pascal_Q($k, $p, $n)</dt> 
<dd>These functions compute the cumulative distribution functions P(k), Q(k) for the Pascal distribution with parameters $p and $n.</dd> 
<dt>gsl_cdf_hypergeometric_P($k, $n1, $n2, $t)</dt> 
 
<dt>gsl_cdf_hypergeometric_Q($k, $n1, $n2, $t)</dt> 
<dd>These functions compute the cumulative distribution functions P(k), Q(k) for the hypergeometric distribution with parameters $n1, $n2 and $t.</dd>
</dl>
<p>To import specific functions, list them in the use line. To import all function exportable by Math::GSL::CDF do</p>

<pre>    use Math::GSL::CDF qw/:all/
</pre>
<p>This is the list of available import tags:</p>
<dl> 
<dt>geometric</dt> 
 
<dt>tdist</dt> 
 
<dt>ugaussian</dt> 
 
<dt>rayleigh</dt> 
 
<dt>pascal</dt> 
 
<dt>exponential</dt> 
 
<dt>gumbel2</dt> 
 
<dt>gumbel1</dt> 
 
<dt>exppow</dt> 
 
<dt>logistic</dt> 
 
<dt>weibull</dt> 
 
<dt>gaussian</dt> 
 
<dt>poisson</dt> 
 
<dt>beta</dt> 
 
<dt>binomial</dt> 
 
<dt>laplace</dt> 
 
<dt>lognormal</dt> 
 
<dt>cauchy</dt> 
 
<dt>fdist</dt> 
 
<dt>chisq</dt> 
 
<dt>gamma</dt> 
 
<dt>hypergeometric</dt> 
 
<dt>negative</dt> 
 
<dt>pareto</dt> 
 
<dt>flat</dt> 

</dl>
<p>For example the beta tag contains theses functions : gsl_cdf_beta_P, gsl_cdf_beta_Q, gsl_cdf_beta_Pinv, gsl_cdf_beta_Qinv .</p>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
