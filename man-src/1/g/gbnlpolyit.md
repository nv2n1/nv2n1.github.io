---
title: "gbnlpolyit(1)"
name: "gbnlpolyit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbnlpolyit/"
description: "gbnlpolyit – Non linear polyit regression"
---

<p>gbnlpolyit – Non linear polyit regression</p> <h2>SYNOPSIS</h2>
<pre><code>gbnlpolyit [options] &lt;function definition&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Non linear polyit estimation. Minimize the negative log-likelihood</p>
<dl> 
 
<dd>sum_{h=0}^{L-1} log(A+h) - sum_{l=1}^L sum_{h=0}^{n_l-1} log(a_l+h)</dd>
</dl>
<p>for the Polya specification or</p>
<dl> 
 
<dd>L log(A) - sum_{l=1}^L n_l log(a_l)</dd>
</dl>
<p>for the multinomial specification, where A = sum_{l=1}^L a_l and L is the number of alternatives. The input data file should contain L rows, one for each alternative, of the type n x1 ... XN. The first column contains the dependent variable (# of observations) and the other columns the independent variables. The model is specified by a function a_l=g(x1,x2...) where x1,.. XN stands for the first, second .. N-th column of independent variables.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-O</b></dt> 
<dd>type of output (default 0)</dd> 
<dt>0</dt> 
<dd>parameters and log-like (ll)</dd> 
<dt>1</dt> 
<dd>marginal effects</dd> 
<dt>2</dt> 
<dd>marginal elasticities</dd> 
<dt>3</dt> 
<dd>n_l n*_l a*_l *=estimated</dd> 
<dt>4</dt> 
<dd>occupancies classes</dd> 
<dt><b>-F</b></dt> 
<dd>input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-V</b></dt> 
<dd>standard errors and p-scores of diff. from zero using bootstrap</dd> 
<dt><b>-r</b></dt> 
<dd>number of replicas (default 20)</dd> 
<dt><b>-v</b></dt> 
<dd>verbosity level (default 0)</dd> 
<dt>0</dt> 
<dd>just results</dd> 
<dt>1</dt> 
<dd>comment headers</dd> 
<dt>2</dt> 
<dd>summary statistics</dd> 
<dt>3</dt> 
<dd>covariance matrix</dd> 
<dt>4</dt> 
<dd>minimization steps</dd> 
<dt>5</dt> 
<dd>model definition</dd> 
<dt><b>-R</b></dt> 
<dd>set the rng seed (default 0)</dd> 
<dt><b>-M</b></dt> 
<dd>set the model to use (default 0) |</dd> 
<dt>0</dt> 
<dd>Polya</dd> 
<dt>1</dt> 
<dd>multinomial</dd> 
<dt><b>-A</b></dt> 
<dd>MLL optimization options (default 0.01,0.1,100,1e-6,1e-6,5) fields are step,tol,iter,eps,msize,algo. Empty fields for default</dd> 
<dt>step</dt> 
<dd>initial step size of the searching algorithm</dd> 
<dt>tol</dt> 
<dd>line search tolerance iter: maximum number of iterations</dd> 
<dt>eps</dt> 
<dd>gradient tolerance : stopping criteria ||gradient||&lt;eps</dd> 
<dt>algo</dt> 
<dd>optimization methods: 0 Fletcher-Reeves, 1 Polak-Ribiere, 2 Broyden-Fletcher-Goldfarb-Shanno, 3 Steepest descent, 4 simplex, 5 Broyden-Fletcher-Goldfarb-Shanno-2</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
