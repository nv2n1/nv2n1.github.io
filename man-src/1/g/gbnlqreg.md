---
title: "gbnlqreg(1)"
name: "gbnlqreg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbnlqreg/"
description: "gbnlqreg – Non linear quantile regression"
---

<p>gbnlqreg – Non linear quantile regression</p> <h2>SYNOPSIS</h2>
<pre><code>gbnlqreg [options] &lt;function definition&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Non linear quantile regression. Read data in columns (X_1 .. X_N). The model is specified by a function f(x1,x2...) using variables names x1,x2,..,xN for the first, second .. N-th column of data. f(x1,x2,...) are assumed i.i.d.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-O</b></dt> 
<dd>type of output (default 0)</dd> 
<dt>0</dt> 
<dd>parameters</dd> 
<dt>1</dt> 
<dd>parameters and errors</dd> 
<dt>2</dt> 
<dd>&lt;variables&gt; and residuals</dd> 
<dt>3</dt> 
<dd>parameters and variance matrix</dd> 
<dt><b>-V</b></dt> 
<dd>variance matrix estimation (default 0)</dd>
<dd>0 &lt;gradF gradF^t&gt; 1 &lt; J^{-1} &gt; 2 &lt; H^{-1} &gt; 3 &lt; H^{-1} J H^{-1} &gt;</dd></dl>
<dl> 
<dt><b>-q</b></dt> 
<dd>set the quantile (default .5)</dd> 
<dt><b>-M</b></dt> 
<dd>choose optimization method (default 0)</dd> 
<dt>0</dt> 
<dd>Nelder-Mead Simplex o(N)</dd> 
<dt>1</dt> 
<dd>Nelder-Mead Simplex o(N^2)</dd> 
<dt><b>-s</b></dt> 
<dd>initial simplex scaling (default 1)</dd> 
<dt><b>-e</b></dt> 
<dd>minimization tolerance (default 1e-5)</dd> 
<dt><b>-F</b></dt> 
<dd>input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd> 
<dt><b>-v</b></dt> 
<dd>verbosity level (default 0)</dd> 
<dt>0</dt> 
<dd>just results</dd> 
<dt>1</dt> 
<dd>comment headers</dd> 
<dt>2</dt> 
<dd>summary statistics</dd> 
<dt>2</dt> 
<dd>summary statistics</dd> 
<dt>3</dt> 
<dd>covariance matrix</dd> 
<dt>4</dt> 
<dd>minimization steps</dd> 
<dt>5</dt> 
<dd>model definition</dd> 
<dt><b>-N</b></dt> 
<dd>max minimization steps (default 500)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
