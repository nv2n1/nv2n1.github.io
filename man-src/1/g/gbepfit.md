---
title: "gbepfit(1)"
name: "gbepfit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbepfit/"
description: "gbepfit – Fit a symmetric power exponential density"
---

<p>gbepfit – Fit a symmetric power exponential density</p> <h2>SYNOPSIS</h2>
<pre><code>gbepfit [options]</code></pre><h2>DESCRIPTION</h2>
<p>Fit symmetric power exponential density using maximum-likelihood or the method of moments.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-O</b></dt> 
<dd>output type (default 0)</dd> 
<dt>0</dt> 
<dd>parameter b a m and log-likelihood</dd> 
<dt>1</dt> 
<dd>the estimated distribution function computed on the provided points</dd> 
<dt>2</dt> 
<dd>the estimated density function computed on the provided points</dd> 
<dt>3</dt> 
<dd>parameters b a m and their standard errors</dd> 
<dt><b>-x</b></dt> 
<dd>set initial conditions b,a,m (default 2,1,0)</dd> 
<dt><b>-m</b></dt> 
<dd>the mode is not estimated but is set to the value provided</dd> 
<dt><b>-s</b></dt> 
<dd>number of intervals to explore at each iteration (default 10)</dd> 
<dt><b>-V</b></dt> 
<dd>verbosity level (default 0)</dd> 
<dt>0</dt> 
<dd>just the final result</dd> 
<dt>1</dt> 
<dd>headings and summary table</dd> 
<dt>2</dt> 
<dd>intermediate steps results</dd> 
<dt>3</dt> 
<dd>intermediate steps internals</dd> 
<dt>4+</dt> 
<dd>details of optim. routine</dd> 
<dt><b>-M</b></dt> 
<dd>active estimation steps. The value is the sum of (default 7)</dd> 
<dt>1</dt> 
<dd>initial estimation based on method of moments</dd> 
<dt>2</dt> 
<dd>global optimization not considering lack of smoothness in m</dd> 
<dt>4</dt> 
<dd>local optimization taking non-smoothness in m into consideration</dd> 
<dt><b>-G</b></dt> 
<dd>set global optimization options. Fields are step,tol,iter,eps,msize,algo. Empty field implies default (default .1,1e-2,100,1e-3,1e-5,3)</dd> 
<dt><b>-I</b></dt> 
<dd>set local optimization options. Fields are step,tol,iter,eps,msize,algo. Empty field implies default (default .01,1e-4,200,1e-4,1e-5,5)</dd> 
<dt><b>-F</b></dt> 
<dd>input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd>
</dl>
<p>The optimization parameters are step initial step size of the searching algorithm</p>
<dl> 
<dt>tol</dt> 
<dd>line search tolerance iter: maximum number of iterations</dd> 
<dt>eps</dt> 
<dd>gradient tolerance : stopping criteria ||gradient||&lt;eps</dd> 
<dt>msize</dt> 
<dd>simplex max size : stopping criteria ||max edge||&lt;msize</dd> 
<dt>algo</dt> 
<dd>optimization methods: 0 Fletcher-Reeves, 1 Polak-Ribiere, 2 Broyden-Fletcher-Goldfarb-Shanno, 3 Steepest descent, 4 Nelder-Mead simplex, 5 Broyden-Fletcher-Goldfarb-Shanno v.2, 6 Nelder-Mead simplex ver. 2, 7 Nelder-Mead simplex rnd init.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbepfit -m 1 -M 6 &lt;file</dt> 
<dd>estimate a and b with m=1 and skipping initial method of moments estimation</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
