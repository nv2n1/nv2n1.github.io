---
title: "statreport(1)"
name: "statreport"
section: "1"
letter: "s"
url: "/docs/linux/man/1-statreport/"
description: "statreport – Compute summary statistics for tab-delimited data files."
---

<p><b>statreport</b> - Compute summary statistics for tab-delimited data files.</p> <h2>SYNOPSIS</h2>
<pre><code>statreport [OPTIONS] file1 [file2 file3 ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Compute summary statistics for tab-delimited data files.</p> <h2>ALL OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>Produce help message.</dd> 
<dt><b>-V</b>, <b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd> 
<dt><b>-s</b> <i>arg</i> (=10%), <b>–skip</b> <i>arg</i> (=10%)</dt> 
<dd>Number of initial lines to skip.</dd> 
<dt><b>-x</b> <i>arg</i> (=1), <b>–subsample</b> <i>arg</i> (=1)</dt> 
<dd>Factor by which to sub-sample.</dd> 
<dt><b>-u</b> <i>arg</i>, <b>–until</b> <i>arg</i></dt> 
<dd>Read up to this iteration.</dd> 
<dt><b>-I</b> <i>arg</i>, <b>–ignore</b> <i>arg</i></dt> 
<dd>Do not analyze these fields.</dd> 
<dt><b>-S</b> <i>arg</i>, <b>–select</b> <i>arg</i></dt> 
<dd>Analyze only these fields.</dd> 
<dt><b>-i</b>, <b>–individual</b></dt> 
<dd>Show results for individual files separately also.</dd> 
<dt><b>–truth</b> <i>arg</i></dt> 
<dd>True value</dd> 
<dt><b>–min</b> <i>arg</i></dt> 
<dd>Required minimum number of lines to read.</dd> 
<dt><b>–mean</b></dt> 
<dd>Show mean and standard deviation.</dd> 
<dt><b>–mode</b></dt> 
<dd>Show mode (with precision)</dd> 
<dt><b>–log-mean</b></dt> 
<dd>Show log mean of X given log X.</dd> 
<dt><b>–median</b></dt> 
<dd>Show median and confidence level.</dd> 
<dt><b>–confidence</b> <i>arg</i> (=0.95)</dt> 
<dd>Confidence interval levels (colon-separated).</dd> 
<dt><b>–BCI</b> <i>arg</i> (=HPD)</dt> 
<dd>Type of Bayesian Credible Interval (BCI): HPD or central</dd> 
<dt><b>-p</b> <i>arg</i> (=4), <b>–precision</b> <i>arg</i> (=4)</dt> 
<dd>Number of significant figures.</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
