---
title: "kmc_tools-filter(1)"
name: "kmc_tools-filter"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmc_tools-filter/"
description: "kmc_tools-filter – filter out reads with too small number of k-mers"
---

<p>kmc_tools-filter – filter out reads with too small number of k-mers</p> <h2>SYNOPSIS</h2>
<pre><code>kmc_tools filter &lt;kmc_input_db&gt; [kmc_input_db_params] &lt;input_read_set&gt; [input_read_set_params] &lt;output_read_set&gt; [output_read_set_params]</code></pre><h2>DESCRIPTION</h2>
<p>This command filters out reads with too small number of k-mers.</p> <h2>OPTIONS</h2> <pre>For k-mers database there are additional parameters:</pre> <p><b>-ci&lt;value&gt;</b></p>
<p>exclude k-mers occurring less than &lt;value&gt; times</p>
<p><b>-cx&lt;value&gt;</b></p>
<p>exclude k-mers occurring more of than &lt;value&gt; times</p>
<p>For the input set of reads there are additional parameters:</p>
<p><b>-ci&lt;value&gt;</b></p>
<p>remove reads containing less k-mers than value. It can be integer or floating number in range [0.0;1.0]</p>
<p><b>-ci&lt;value&gt;</b></p>
<p>remove reads containing more k-mers than value. It can be integer or floating number in range [0.0;1.0]</p>
<p><b>-f&lt;a/q&gt;</b></p>
<p>input in FASTA format (-fa), FASTQ format (-fq); default: FASTQ</p> <pre>For the output set of reads there are additional parameters:</pre> <p><b>-f&lt;a/q&gt;</b></p>
<p>output in FASTA format (-fa), FASTQ format (-fq); default: same as input</p> <h2>EXAMPLE</h2> <pre>kmc_tools filter kmc_db -ci3 input.fastq -ci0.5 -cx1.0 filtered.fastq
kmc_tools filter kmc_db input.fastq -ci10 -cx100 filtered.fastq</pre> <h2>AUTHOR</h2>
<p>KMC was originally written by:</p>

<p>•Sebastian Deorowicz (<i></i> &lt;sebastian.deorowicz@polsl.pl&gt;)</p>

<p>•Marek Kokot</p>

<p>•Szymon Grabowski</p>

<p>•Agnieszka Debudaj-Grabysz</p> <h2>COPYING</h2>
<p>KMC is a free software distributed under GNU GPL3 licence for academic, research, and commercial use.</p>
