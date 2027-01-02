---
title: "gbglreg(1)"
name: "gbglreg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbglreg/"
description: "gbglreg – Estimate general linear regression model"
---

<p>gbglreg – Estimate general linear regression model</p> <h2>SYNOPSIS</h2>
<pre><code>gbglreg [options]</code></pre><h2>DESCRIPTION</h2>
<p>General Linear regression. Data are read in columns (X_1 .. X_N Y). The last column contains the dependent observations. With option <b>-w</b> standard errors associated with the observations can be provided. In this case data are read as (X_1...X_N,Y,std(Y)).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-M</b></dt> 
<dd>the regression model (default 1)</dd> 
<dt>0</dt> 
<dd>with estimated intercept</dd> 
<dt>1</dt> 
<dd>with zero intercept</dd> 
<dt><b>-w</b></dt> 
<dd>consider standard errors</dd> 
<dt><b>-O</b></dt> 
<dd>the type of output (default 0)</dd> 
<dt>0</dt> 
<dd>regression coefficients</dd> 
<dt>1</dt> 
<dd>regression coefficients and errors</dd> 
<dt>2</dt> 
<dd>x, fitted y, error on y, residual</dd> 
<dt>3</dt> 
<dd>coefficients and variance matrix</dd> 
<dt>4</dt> 
<dd>coefficients and explained variance</dd> 
<dt><b>-V</b></dt> 
<dd>method to estimate variance matrix (default 0)</dd> 
<dt>0</dt> 
<dd>ordinary least square estimator</dd> 
<dt>1</dt> 
<dd>heteroscedastic consistent White estimator</dd> 
<dt>2</dt> 
<dd>Hinkley adjusted White estimator</dd> 
<dt>3</dt> 
<dd>Horn-Horn-Duncan adjusted White estimator</dd> 
<dt>4</dt> 
<dd>jacknife estimator</dd> 
<dt><b>-v</b></dt> 
<dd>verbosity level (default 0)</dd> 
<dt>0</dt> 
<dd>just output</dd> 
<dt>1</dt> 
<dd>commented headings</dd> 
<dt>2</dt> 
<dd>model details</dd> 
<dt><b>-h</b></dt> 
<dd>print this help</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
