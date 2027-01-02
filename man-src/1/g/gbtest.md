---
title: "gbtest(1)"
name: "gbtest"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbtest/"
description: "gbtest – Compute statistical tests on data"
---

<p>gbtest – Compute statistical tests on data</p> <h2>SYNOPSIS</h2>
<pre><code>gbtest [options] &lt;tests list&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Compute statistical tests on data. Each test is specified by a unique name and optional parameters follows, separated by commas. Depending on the test, one, two or three columns of data are expected. '1 dist' tests expect data in [0,1] from a distribution function. '1 sample' tests expect a single columns. Test on 'pairs' expect two columns of equal length. Test on '2 samples' expect two columns of data, possibly of different length. Test on 2+ and 3+ samples expect a varying number of columns. If more columns are provided, the test is repeated for any column in the case of 1 sample test, and any couple of columns in the case of 2 sample tests. In the last case, the output is expressed in matrix format, with estimated statistics on the lower triangle and p-scores (if requested) on the upper. The removal of 'nan' entries is automatic, and is performed consistently with the nature of the test.</p>
<p>Tests typically assume 1, 2 or 3+ samples. Available tests are:</p>
<dl> 
<dt>D+,D-,D,V 1 dist</dt> 
<dd>Kolmogorov-Smirnov tests on cumulated data</dd> 
<dt>W2,A2,U2</dt> 
<dd>1 dist Cramer-von Mises tests on cumulated data</dd> 
<dt>CHI2-1</dt> 
<dd>1 samp Chi-Sqrd, 1 samp. 2nd column: th. prob.</dd> 
<dt>WILCO</dt> 
<dd>1 samp Wilcoxon signed-rank test (mode=0)</dd> 
<dt>TS</dt> 
<dd>1 samp Student's T (mean=0)</dd> 
<dt>TR-TP</dt> 
<dd>1 samp Test of randomness: turning points</dd> 
<dt>TR-DS</dt> 
<dd>1 samp Test of randomness: difference sign</dd> 
<dt>TR-RT</dt> 
<dd>1 samp Test of randomness: rank test</dd> 
<dt>R</dt> 
<dd>pairs Pearson's correlation coefficient</dd> 
<dt>RHO</dt> 
<dd>pairs Spearman's Rho rank correlation</dd> 
<dt>TAU</dt> 
<dd>pairs Kendall's Tau correlation</dd> 
<dt>CHI2-2</dt> 
<dd>pairs Chi-Sqrd, 2 samples</dd> 
<dt>TP</dt> 
<dd>pairs Student's T with paired samples</dd> 
<dt>WILCO2</dt> 
<dd>pairs Wilcoxon test on paired samples</dd> 
<dt>KS</dt> 
<dd>2 samp Kolmogorov-Smirnov test</dd> 
<dt>T</dt> 
<dd>2 samp Student's T with same variances</dd> 
<dt>TH</dt> 
<dd>2 samp Student's T with different variances</dd> 
<dt>F</dt> 
<dd>2 samp F-Test for different variances</dd> 
<dt>WMW</dt> 
<dd>2 samp Wilcoxon-Mann-Whitney U</dd> 
<dt>FP</dt> 
<dd>2 samp Fligner-Policello standardized U^</dd> 
<dt>LEV-MEAN</dt> 
<dd>2+ samp Levene equality of variances using means</dd> 
<dt>LEV-MED</dt> 
<dd>2+ samp Levene equality of variances using medians</dd> 
<dt>KW</dt> 
<dd>3+ samp Kruscal-Wallis test on 3+ samples</dd> 
<dt>CHI2-N</dt> 
<dd>3+ samp Multi-columns contingency table analysis</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>compute associated significance</dd> 
<dt><b>-s</b></dt> 
<dd>input data are already sorted in ascending order</dd> 
<dt><b>-F</b></dt> 
<dd>specify the input fields separators (default &quot; \t&quot;)</dd> 
<dt><b>-o</b></dt> 
<dd>set the output format (default '%12.6e')</dd> 
<dt><b>-v</b></dt> 
<dd>verbosity: 0 none, 1 headings, 2+ description (default 0)</dd> 
<dt><b>-h</b></dt> 
<dd>this help</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gbtest FP &lt; file</dt> 
<dd>compute the Fligner-Policello test on the columns of 'file', considering all possible pairings.</dd> 
<dt>gbtest KW -p &lt; file</dt> 
<dd>compute the Kruscal-Wallis test and its p-score on the first three columns of data in 'file'</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Giulio Bottazzi</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gbutils@googlegroups.com&gt;</p>
<p>Package home page &lt;http://cafim.sssup.it/~giulio/software/gbutils/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2018 Giulio Bottazzi This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License (version 2) as published by the Free Software Foundation;</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
