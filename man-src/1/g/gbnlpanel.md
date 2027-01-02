---
title: "gbnlpanel(1)"
name: "gbnlpanel"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbnlpanel/"
description: "gbnlpanel – Non-linear panel regression"
---

<p>gbnlpanel – Non-linear panel regression</p> <h2>SYNOPSIS</h2>
<pre><code>gbnlpanel [options] &lt;FUN&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Each row of a block represents a single process realization. Blocks are separated by two white spaces and represent model variables, columns represent the time variable. Input is read as (X1_[r,t],...,Xj_[r,t],... XN_[r,t]), where r is the row, t the column and j the block. The model assumes that</p>
<p>FUN(X1_[r,t],...,XN_[t,t]) - c_r = e_{r,t}</p>
<p>with e i.i.d and 'c' arow specific element, which can be fixed (fixed effect) or a normal random variable (random effect).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-M</b></dt> 
<dd>type of model (default 0)</dd> 
<dt>0</dt> 
<dd>fixed effects</dd> 
<dt>1</dt> 
<dd>random effects</dd> 
<dt><b>-O</b></dt> 
<dd>type of output (default 0)</dd> 
<dt>0</dt> 
<dd>parameters</dd> 
<dt>1</dt> 
<dd>parameters and errors</dd> 
<dt>2</dt> 
<dd>&lt;variables&gt; and panel statistics</dd> 
<dt>3</dt> 
<dd>parameters and variance matrix</dd> 
<dt><b>-V</b></dt> 
<dd>variance matrix estimation (default 0)</dd> 
<dt>0</dt> 
<dd>&lt; J^{-1} &gt;, computed via fully-reduced log-likelihood</dd> 
<dt>1</dt> 
<dd>&lt; H^{-1} &gt;, computed via fully-reduced log-likelihood</dd> 
<dt>2</dt> 
<dd>&lt; H^{-1} J H^{-1} &gt;, computed via fully-reduced log-likelihood</dd> 
<dt>3</dt> 
<dd>&lt; J^{-1} &gt;, computed via non-reduced log-likelihood</dd> 
<dt>4</dt> 
<dd>&lt; H^{-1} &gt;, computed via non-reduced log-likelihood</dd> 
<dt>5</dt> 
<dd>&lt; H^{-1} J H^{-1} &gt;, computed via non-reduced log-likelihood</dd> 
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
<dt><b>-e</b></dt> 
<dd>minimization tolerance (default 1e-6)</dd> 
<dt><b>-F</b></dt> 
<dd>input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd> 
<dt><b>-A</b></dt> 
<dd>comma separated MLL optimization options: step,tol,iter,eps,msize,algo. Use empty fields for default. (default 0.1,0.01,500,1e-6,1e-6,0)</dd> 
<dt>step</dt> 
<dd>initial step size of the searching algorithm</dd> 
<dt>tol</dt> 
<dd>line search tolerance iter: maximum number of iterations</dd> 
<dt>eps</dt> 
<dd>gradient tolerance : stopping criteria ||gradient||&lt;eps</dd> 
<dt>algo</dt> 
<dd>optimization methods: 0 Fletcher-Reeves, 1 Polak-Ribiere, 2 Broyden-Fletcher-Goldfarb-Shanno, 3 Steepest descent (not recommended), 4 simplex, 5 Broyden-Fletcher-Goldfarb-Shanno-2</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbnlpanel 'x1-a*x2-c,a=0,c=0' &lt; data.dat</dt> 
<dd>linear panel regression with one independent variable</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
