---
title: "gbrand(1)"
name: "gbrand"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbrand/"
description: "gbrand – Sampling from random distributions"
---

<p>gbrand – Sampling from random distributions</p> <h2>SYNOPSIS</h2>
<pre><code>gbrand [options] NAME PARAMETERS...</code></pre><h2>DESCRIPTION</h2>
<p>Generates a grid of i.i.d. samples from a distribution. The name of the distribution and its parameters are specified on the command line. the column index. Indeces start from 1. If more than one function are provided they are printed one after the other. The type of random number generator and the default seed can be set with the environment variables GSL_RNG_TYPE and GSL_RNG_SEED, respectively, as documented in GSL manual.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>specify number of rows (default 1)</dd> 
<dt><b>-c</b></dt> 
<dd>specify number of columns (default 1)</dd> 
<dt><b>-R</b></dt> 
<dd>set the seed (default 1)</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd>
</dl> <h3>List of valid distributions (with parameters):</h3>
<dl> 
<dt>beta</dt> 
<dd>a,b = shape parameters</dd> 
<dt>binomial</dt> 
<dd>p = probability, N = number of trials</dd> 
<dt>bivariate-gaussian</dt> 
<dd>sigmax = x std.dev., sigmay = y std.dev., rho = correlation</dd> 
<dt>cauchy</dt> 
<dd>a = scale parameter</dd> 
<dt>chisq</dt> 
<dd>nu = degrees of freedom</dd> 
<dt>dir-2d</dt> 
<dd>none</dd> 
<dt>dir-3d</dt> 
<dd>none</dd> 
<dt>dir-nd</dt> 
<dd>n1 = number of dimensions of hypersphere</dd> 
<dt>erlang</dt> 
<dd>a = scale parameter, b = order</dd> 
<dt>exponential</dt> 
<dd>mu = mean value</dd> 
<dt>exppow</dt> 
<dd>a = scale parameter, b = power (1=exponential, 2=gaussian)</dd> 
<dt>aexppow</dt> 
<dd>m = mode, al = left scale, ar = right scale, bl = left shape, br = right shape</dd> 
<dt>fdist</dt> 
<dd>nu1, nu2 = degrees of freedom parameters</dd> 
<dt>flat</dt> 
<dd>a = lower limit, b = upper limit</dd> 
<dt>gamma</dt> 
<dd>a = order, b = scale</dd> 
<dt>gaussian-tail</dt> 
<dd>a = lower limit, sigma = standard deviation</dd> 
<dt>gaussian</dt> 
<dd>sigma = standard deviation</dd> 
<dt>geometric</dt> 
<dd>p = bernoulli trial probability of success</dd> 
<dt>gumbel1</dt> 
<dd>a = order, b = scale parameter</dd> 
<dt>gumbel2</dt> 
<dd>a = order, b = scale parameter</dd> 
<dt>hypergeometric</dt> 
<dd>n1 = # tagged, n2 = # untagged, t = number of trials</dd> 
<dt>laplace</dt> 
<dd>a = scale parameter</dd> 
<dt>landau</dt> 
<dd>none</dd> 
<dt>levy</dt> 
<dd>c = scale, a = power (1=cauchy, 2=gaussian)</dd> 
<dt>levy-skew</dt> 
<dd>c = scale, a = power (1=cauchy, 2=gaussian), b = skew</dd> 
<dt>logarithmic</dt> 
<dd>p = probability</dd> 
<dt>logistic</dt> 
<dd>a = scale parameter</dd> 
<dt>lognormal</dt> 
<dd>zeta = location parameter, sigma = scale parameter</dd> 
<dt>negative-binomial</dt> 
<dd>p = probability, a = order</dd> 
<dt>pareto</dt> 
<dd>a = power, b = scale parameter</dd> 
<dt>pascal</dt> 
<dd>p = probability, n = order (integer)</dd> 
<dt>poisson</dt> 
<dd>mu = scale parameter</dd> 
<dt>rayleigh-tail</dt> 
<dd>a = lower limit, sigma = scale parameter</dd> 
<dt>rayleigh</dt> 
<dd>sigma = scale parameter</dd> 
<dt>tdist</dt> 
<dd>nu = degrees of freedom</dd> 
<dt>ugaussian-tail</dt> 
<dd>a = lower limit</dd> 
<dt>ugaussian</dt> 
<dd>none</dd> 
<dt>weibull</dt> 
<dd>a = scale parameter, b = exponent</dd> 
<dt>pareto3</dt> 
<dd>a = power, b = exponential parameter, s = scale parameter</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbrand -c 2 -r 100 gaussian 2.5</dt> 
<dd>generate two columns of 100 rows each sampling from a Gaussian distribution with mean 0 and standard deviation 2.5</dd> 
<dt>gbrand -R 145 -r 1000 exponential 1</dt> 
<dd>one hundredth exponantial variates with parameters 1, the the seed of the RNG is set to 145</dd> 
<dt>gbrand -r 10 flat 3 4</dt> 
<dd>ten realizations of the r.v. uniformly distributed in [3,4]</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
