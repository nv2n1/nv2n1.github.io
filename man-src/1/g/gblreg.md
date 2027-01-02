---
title: "gblreg(1)"
name: "gblreg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gblreg/"
description: "gblreg – Estimate linear regression model"
---

<p>gblreg – Estimate linear regression model</p> <h2>SYNOPSIS</h2>
<pre><code>gblreg [options]</code></pre><h2>DESCRIPTION</h2>
<p>Linear regression. Data provided should have independent variable on the 1st column and dependent variable on the 2nd. Standard error on dependent variable can be provided on the 3rd column.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-M</b></dt> 
<dd>the linear regression model (default 0)</dd> 
<dt>0</dt> 
<dd>with estimated intercept</dd> 
<dt>1</dt> 
<dd>with zero intercept</dd> 
<dt><b>-O</b></dt> 
<dd>the type of output (default 0)</dd> 
<dt>0</dt> 
<dd>regression coefficients</dd> 
<dt>1</dt> 
<dd>regression coefficients and errors</dd> 
<dt>2</dt> 
<dd>x, fitted y, error on y, residual</dd> 
<dt><b>-w</b></dt> 
<dd>consider provided standard errors on y</dd> 
<dt><b>-v</b></dt> 
<dd>verbosity level (default 0)</dd> 
<dt>0</dt> 
<dd>just output</dd> 
<dt>1</dt> 
<dd>commented headings</dd> 
<dt>2</dt> 
<dd>model details</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>print this help</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
