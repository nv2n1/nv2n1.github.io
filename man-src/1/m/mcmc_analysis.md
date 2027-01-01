---
title: "mcmc_analysis(1)"
name: "mcmc_analysis"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcmc_analysis/"
description: "mcmc_analysis – Analysis of the MCMC"
---

<p>mcmc_analysis – Analysis of the MCMC</p> <h2>SYNOPSIS</h2>
<pre><code>mcmc_analysis [OPTIONS] MCMC-data ...</code></pre><h2>DESCRIPTION</h2>
<p>This program reads MCMC output, from one or several files, from programs in the BEEP package. It is important that the same columns are present in each input file.</p>
<p>Input format: <br/> Output from MCMC iterations on the format <br/> &lt;likelihood&gt; &lt;tab&gt; &lt;iter&gt; &lt;tab&gt; &lt;params&gt; <br/> where <br/> &lt;likelihood&gt; is the logarithm of the likelihood in float format <br/> &lt;tab&gt; is tab whitespace separating the fields <br/> &lt;iter&gt; is an integer for the ordinal of the iteration <br/> &lt;params&gt; is a list of fields separated by semicolons containing <br/> the parameters of the MCMC.</p>
<p> <br/> The MCMC params are typed and given names by the first line in the file, <br/> which is on the format <br/> # L &lt;tab&gt; N &lt;tab&gt; [&lt;name&gt;(&lt;type&gt;)]+ <br/> The names ought to be unique, but do not have to be. The &lt;type&gt; is one <br/> of <br/> float <br/> logfloat <br/> integer <br/> tree <br/> orthologypairs <br/> and used to infer how to parse and analyze the rest of the lines.</p>
<p>Output format: <br/> A report on the MCMC run, with posterior estimates of the parameters.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <b>[<i>FLOAT|</i><i>INT]</i></b></dt> 
<dd>The percentage (0 &lt;= x &lt;1), or the number of (x is integer &gt;= 1) of the input to be discarded as burnin. Default: 0.1.</dd> 
<dt><b>-p</b> <b><i>STRING</i></b></dt> 
<dd>Plot the parameter named &lt;string&gt;. Output is two columns, the iteration number and the parameter's value in the iteration.</dd> 
<dt><b>-i</b> <b><i>STRING</i></b></dt> 
<dd>Ignore the named parameter. See header line in MCMC output for column names. You can name several columns at once using a comma-delimited format, (e.g. -i Length,Name). No spaces allowed between column names.</dd> 
<dt><b>-t</b></dt> 
<dd>Output LaTex for the analysis.</dd> 
<dt><b>-l</b></dt> 
<dd>Count and report the number of samples in the input file.</dd> 
<dt><b>-mp</b> <b><i>NT</i></b></dt> 
<dd>The maximum number of points to plot.</dd> 
<dt><b>-sp</b></dt> 
<dd>Explicitly indicate points in plots.</dd> 
<dt><b>-coda</b></dt> 
<dd>Output file for the CODA package in R</dd> 
<dt><b>-codatrees</b></dt> 
<dd>Same as -coda, but includes tree parameters. Each tree is output as an integer ID (order of visitation in chain, 1,2,...). Make sure to use -i to hide any trees containing lengths/times/rates.</dd> 
<dt><b>-P</b></dt> 
<dd>Parallel chains. This implies that several files of (parallel) samples are listed.  </dd>
</dl> <h2>URL</h2>
<dl> 
<dt>The prime-phylo home page: http://prime.sbc.su.se</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>primeDTLSR</b>(1), <b>primeGSRf</b>(1), <b>primeGEM</b>(1), <b><a href="/docs/linux/man/1-chainsaw/">chainsaw</a></b>(1), <b>reconcile</b>(1), <b>reroot</b>(1), <b>tree2leafnames</b>(1), <b>treesize</b>(1)</p>
