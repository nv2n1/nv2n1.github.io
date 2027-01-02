---
title: "gbnlprobit(1)"
name: "gbnlprobit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbnlprobit/"
description: "gbnlprobit – Non linear probit regression"
---

<p>gbnlprobit – Non linear probit regression</p> <h2>SYNOPSIS</h2>
<pre><code>gbnlprobit [options] &lt;function definition&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Non linear probit estimation. Minimize the negative log-likelihood</p>
<dl> 
 
<dd>sum_{i in N_0} log(1-F(g(X_i))) + sum_{i in N_1} log(F(g(X_i)))</dd>
</dl>
<p>where N_0 and N_1 are the sets of 0 and 1 observations, g is a generic function of the independent variables and F is the normal CDF. It is also possible to minimize the score function</p>
<p>w_0 sum_{i in N_0} theta(F(g(X_i))-t) +</p>
<dl> 
 
<dd>w_1 sum_{i in N_1} theta(t-F(g(X_i)))</dd>
</dl>
<p>where theta is the Heaviside function and t a threshold level. Weights w_0 and w_1 scale the contribution of the two subpopulations. The first column of data contains 0/1 entries. Successive columns are independent variables. The model is specified by a function g(x1,x2...) where x1,.. stands for the first,second .. N-th column independent variables.</p> <h3>options:</h3>
<dl> 
<dt><b>-O</b></dt> 
<dd>type of output (default 0)</dd> 
<dt>0</dt> 
<dd>parameters</dd> 
<dt>1</dt> 
<dd>parameters and errors</dd> 
<dt>2</dt> 
<dd>&lt;variables&gt; and probabilities</dd> 
<dt>3</dt> 
<dd>parameters and variance matrix</dd> 
<dt>4</dt> 
<dd>marginal effects</dd> 
<dt><b>-V</b></dt> 
<dd>variance matrix estimation (default 0)</dd> 
<dt>0</dt> 
<dd>&lt;gradF gradF^t&gt;</dd> 
<dt>1</dt> 
<dd>&lt; J^{-1} &gt;</dd> 
<dt>2</dt> 
<dd>&lt; H^{-1} &gt;</dd> 
<dt>3</dt> 
<dd>&lt; H^{-1} J H^{-1} &gt;</dd> 
<dt><b>-z</b></dt> 
<dd>take zscore (not of 0/1 dummies)</dd> 
<dt><b>-F</b></dt> 
<dd>input fields separators (default &quot; \t&quot;)</dd> 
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
<dd>minimization steps (default 10)</dd> 
<dt>5</dt> 
<dd>model definition</dd> 
<dt><b>-g</b></dt> 
<dd>set number of point for global optimal threshold identification</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd> 
<dt><b>-t</b></dt> 
<dd>set threshold value (default 0)</dd> 
<dt>0</dt> 
<dd>ignore threshold</dd> 
<dt>(0,1)</dt> 
<dd>user provided threshold</dd> 
<dt>1</dt> 
<dd>compute optimal only global</dd> 
<dt>2</dt> 
<dd>compute optimal</dd> 
<dt><b>-M</b></dt> 
<dd>estimation method</dd> 
<dt>0</dt> 
<dd>maximum likelihood</dd> 
<dt>1</dt> 
<dd>min. score (w0=w1=1)</dd> 
<dt>2</dt> 
<dd>min. score (w0=1/N0, w1=1/N1)</dd> 
<dt><b>-A</b></dt> 
<dd>MLL optimization options (default 0.01,0.1,100,1e-6,1e-6,5) fields are step,tol,iter,eps,msize,algo. Empty fields for default</dd> 
<dt>step</dt> 
<dd>initial step size of the searching algorithm</dd> 
<dt>tol</dt> 
<dd>line search tolerance iter: maximum number of iterations</dd> 
<dt>eps</dt> 
<dd>gradient tolerance : stopping criteria ||gradient||&lt;eps</dd> 
<dt>algo</dt> 
<dd>optimization methods: 0 Fletcher-Reeves, 1 Polak-Ribiere, 2 Broyden-Fletcher-Goldfarb-Shanno, 3 Steepest descent, 4 simplex</dd> 
<dt><b>-B</b></dt> 
<dd>score optimization options (default 0.1,100,1e-6) fields are step,iter,msize. Empty fields for default</dd> 
<dt>step</dt> 
<dd>initial step size of the searching algorithm</dd> 
<dt>iter</dt> 
<dd>maximum number of iterations</dd> 
<dt>msize</dt> 
<dd>max size, stopping criteria simplex dim. &lt;max size optimization method is simplex</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
