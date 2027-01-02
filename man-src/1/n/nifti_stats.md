---
title: "nifti_stats(1)"
name: "nifti_stats"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nifti_stats/"
description: "nifti_stats – compute NIfTI statistical functions"
---

<p>nifti_stats – compute NIfTI statistical functions</p> <h2>SYNOPSIS</h2>
<pre><code>nifti_stats [-q|-d|-1|-z] value CODE [p1 p2 p3]</code></pre><h2>DESCRIPTION</h2>
<p>nifti_stats supports several distributions (normal, uniform, logistic, chi, etc.) and calculates density or cummulative distribution function (and many more). Values are printed to stdout and can be piped to other tools.</p>

<dl> 
<dt><i>value</i> can be a single number or in the form bot:top:step.</dt> 
<dd>default ==&gt; output p = Prob(statistic &lt; val).</dd> 
<dt><b>-q</b></dt> 
<dd>==&gt; output is 1-p.</dd> 
<dt><b>-d</b></dt> 
<dd>==&gt; output is density.</dd> 
<dt><b>-1</b></dt> 
<dd>==&gt; output is x such that Prob(statistic &lt; x) = val.</dd> 
<dt><b>-z</b></dt> 
<dd>==&gt; output is z such that Normal cdf(z) = p(val).</dd> 
<dt><b>-h</b></dt> 
<dd>==&gt; output is z such that 1/2-Normal cdf(z) = p(val).</dd>
</dl>
<p>Allowable CODEs:</p>
<dl> 
<dt>CORREL, TTEST, FTEST, ZSCORE, CHISQ, BETA, BINOM, GAMMA, POISSON, NORMAL, FTEST_NONC, CHISQ_NONC, LOGISTIC, LAPLACE, UNIFORM, TTEST_NONC, WEIBULL, CHI, INVGAUSS, EXTVAL, PVAL, LOGPVAL and LOG10PVAL</dt> 

<dd>Following CODE are distributional parameters, as needed.</dd></dl>
<p>Results are written to stdout, 1 number per output line.</p> <h2>EXAMPLE</h2>
<p>Piping output into AFNI program 1dplot:</p>
<dl> 
 
<dd>nifti_stats <b>-d</b> 0:4:.001 INVGAUSS 1 3 | 1dplot <b>-dx</b> 0.001 <b>-stdin</b>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libnifti</b>(1), <b>nifti_tool</b>(1), <b>nifti1_test</b>(1).</p>
<p>Homepage: <i>http://niftilib.sourceforge.net</i></p>
 <h2>AUTHOR</h2>
<p>RW Cox - SSCC/NIMH/NIH/DHHS/USA/EARTH - March 2004</p>
<p>This manual page was written by Michael Hanke &lt;michael.hanke@gmail.com&gt;, for the Debian project (but may be used by others).</p>
