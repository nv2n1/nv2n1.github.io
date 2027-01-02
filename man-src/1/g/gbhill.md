---
title: "gbhill(1)"
name: "gbhill"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbhill/"
description: "gbhill – Hill Maximum Likelihhod estimation"
---

<p>gbhill – Hill Maximum Likelihhod estimation</p> <h2>SYNOPSIS</h2>
<pre><code>gbhill [options] &lt;function definition&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Maximum Likelihood estimation of distribution based on extremal (tail) observations. The distributions included are: exponential, pareto1, pareto3, gaussian. Provide the name of the distribution and the initial values of the parameters in the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-O</b></dt> 
<dd>type of output (default 0)</dd> 
<dt>0</dt> 
<dd>parameters and min NLL</dd> 
<dt>1</dt> 
<dd>parameters and errors</dd> 
<dt>2</dt> 
<dd>the distribution function</dd> 
<dt>3</dt> 
<dd>the density function</dd> 
<dt>4</dt> 
<dd>transformed observations: uniform in [0.1] under the null</dd> 
<dt>5</dt> 
<dd>log Renyi residuals: iid uniform in [0.1] under the null</dd> 
<dt>6</dt> 
<dd>Renyi residuals: iid exponential with mean 1 under the null</dd> 
<dt><b>-M</b></dt> 
<dd>method used (default 0)</dd> 
<dt>0</dt> 
<dd>unconditional, upper tail</dd> 
<dt>1</dt> 
<dd>threshold, upper tail</dd> 
<dt>2</dt> 
<dd>unconditional, lower tail</dd> 
<dt>3</dt> 
<dd>threshold, lower tail</dd> 
<dt><b>-V</b></dt> 
<dd>variance matrix estimation (default2)</dd> 
<dt>0</dt> 
<dd>&lt; J^{-1} &gt;</dd> 
<dt>1</dt> 
<dd>&lt; H^{-1} &gt;</dd> 
<dt>2</dt> 
<dd>&lt; H^{-1} J H^{-1} &gt;</dd> 
<dt><b>-v</b></dt> 
<dd>verbosity level (default0)</dd> 
<dt>0</dt> 
<dd>just results</dd> 
<dt>1</dt> 
<dd>comment headers</dd> 
<dt>2</dt> 
<dd>summary statistics</dd>
<dd>3+ minimization steps</dd></dl>
<dl> 
<dt><b>-a</b></dt> 
<dd>print entire set for <b>-O</b> 1,2</dd> 
<dt><b>-u</b></dt> 
<dd>observations or threshold (default 1)</dd> 
<dt><b>-F</b></dt> 
<dd>input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd> 
<dt><b>-A</b></dt> 
<dd>comma separated MLL optimization options step,tol,iter,eps,msize, algo. Use empty fields for default (default 0.01,0.01,100,1e-6,1e-6,5)</dd> 
<dt>step</dt> 
<dd>initial step size of the searching algorithm</dd> 
<dt>tol</dt> 
<dd>line search tolerance iter: maximum number of iterations</dd> 
<dt>eps</dt> 
<dd>gradient tolerance : stopping criteria ||gradient||&lt;eps</dd> 
<dt>algo</dt> 
<dd>optimization methods: 0 Fletcher-Reeves, 1 Polak-Ribiere, 2 Broyden-Fletcher-Goldfarb-Shanno, 3 Steepest descent, 4 simplex, 5 Broyden-Fletcher-Goldfarb-Shanno2.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbhill pareto1 1 1 &lt; file.dat</dt> 
<dd>estimate the Pareto type 1 distribution, initial values are gamma=1 and b=1</dd> 
<dt>gbhill -u .2 pareto1 1 1 &lt; file.dat</dt> 
<dd>the same using only top 20% observations</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
