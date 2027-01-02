---
title: "plfit(1)"
name: "plfit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plfit/"
description: "plfit – fits power-law distributions to empirical data"
---

<p>plfit – fits power-law distributions to empirical data</p> <h2>SYNOPSIS</h2>
<pre><code>plfit [OPTIONS] [infile ...]</code></pre><h2>DESCRIPTION</h2>
<p>Reads data points from each given input file and fits a power-law distribution to them, one by one, according to the method of Clauset, Shalizi and Newman. If no input files are given, the standard input will be processed.</p>
<p>This implementation uses the L-BFGS optimization method to find the optimal alpha for a given xmin in the discrete case. If you want to use the legacy brute-force approach originally published in the above paper, use the <b>-a</b> switch.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>shows this help message</dd> 
<dt><b>-v</b></dt> 
<dd>shows version information</dd> 
<dt><b>-a</b> RANGE</dt> 
<dd>use legacy brute-force search for the optimal alpha when a discrete power-law distribution is fitted. RANGE must be in MIN:STEP:MAX format, the default is 1.5:0.01:3.5.</dd> 
<dt><b>-b</b></dt> 
<dd>brief (but easily parseable) output format</dd> 
<dt><b>-c</b></dt> 
<dd>force continuous fitting even when every sample is an integer</dd> 
<dt><b>-D</b> VALUE</dt> 
<dd>divide each sample in the input data by VALUE to prevent underflows when fitting discrete power-law distribution</dd> 
<dt><b>-e</b> EPS</dt> 
<dd>try to provide a p-value with a precision of EPS when the p-value is calculated using the exact method. The default is 0.01.</dd> 
<dt><b>-f</b></dt> 
<dd>use finite-size correction</dd> 
<dt><b>-m</b> XMIN</dt> 
<dd>use XMIN as the minimum value for x instead of searching for the optimal value</dd> 
<dt><b>-M</b></dt> 
<dd>print the first four central moments (i.e. mean, variance, skewness and kurtosis) of the input data to help assessing the shape of the pdf it may have come from.</dd> 
<dt><b>-p</b> METHOD</dt> 
<dd>use METHOD to calculate the p-value. Must be one of skip, approximate or exact. Default is skip.</dd> 
<dt><b>-s</b> SEED</dt> 
<dd>use SEED to seed the random number generator</dd>
</dl>
