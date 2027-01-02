---
title: "gbacorr(1)"
name: "gbacorr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbacorr/"
description: "gbacorr – Compute auto/cross-correlation coefficients"
---

<p>gbacorr – Compute auto/cross-correlation coefficients</p> <h2>SYNOPSIS</h2>
<pre><code>gbacorr [options]</code></pre><h2>DESCRIPTION</h2>
<p>Compute auto/cross-correlation coefficients</p>
<p>If the input is a single columns x_1...X_T, the autocorrelation function c(t) is printed, defined as</p>
<dl> 
 
<dd>c_{t} = 1/(T-t-1) \sum_i (x_i-m) (x_{i+t}-m) /s^2</dd>
</dl>
<p>where m is the sample average and s the standard deviation. With a second column y_1...y_T, the cross-correlation</p>
<dl> 
 
<dd>c_{t} = 1/(T-t-1) \sum_i (x_i-mx) (y_{i+t}-my) /(sx sy)</dd>
</dl>
<p>is printed where mx and my are the average values of the two columns and sx and sy their standard deviations. With <b>-M</b> 1 it is mx=my=0, the st.dev. is computed accordingly and in the previous formula T-t-1 is replaced by T-t. The range of t is set by option <b>-t</b>. Options</p>
<dl> 
<dt><b>-M</b></dt> 
<dd>choose the method (default '0'):</dd> 
<dt>0</dt> 
<dd>auto/cross-correlation with mean removal,</dd> 
<dt>1</dt> 
<dd>auto/cross-correlation without mean removal</dd> 
<dt><b>-t</b></dt> 
<dd>set range of t (default '0,10'), accept negative integers</dd> 
<dt><b>-p</b></dt> 
<dd>specify the confidence level in (0,1). Interval ac_low,ac_hi has a probability 1-confidence to contain the true value. With this option the output becomes: lag ac ac_low ac_hi.</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbacorr -t 0,2 '<a href="/docs/linux/man/1-file/">file</a>(1)'</dt> 
<dd>first three a.c. coeff. of the first data column</dd> 
<dt>gbacorr -p 0.05 'file(1:2)' x-corr of the first two columns together with</dt> 
<dd>their 5% confidence intervals</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
