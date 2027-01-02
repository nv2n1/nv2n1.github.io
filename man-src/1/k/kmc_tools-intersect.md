---
title: "kmc_tools-intersect(1)"
name: "kmc_tools-intersect"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmc_tools-intersect/"
description: "kmc_tools-intersect – calculate intersection of two KMC databases"
---

<p>kmc_tools-intersect – calculate intersection of two KMC databases</p> <h2>SYNOPSIS</h2>
<pre><code>kmc_tools intersect &lt;input1 [input1_params]&gt; &lt;input2 [input2_params]&gt; &lt;output [output_params]&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The output database will contain only k-mers that are present in both input sets. The counter value in the output database is equal to the lower counter value in the input.</p> <h2>OPTIONS</h2>
<p>For each input there are additional parameters:</p>
<p><b>-ci&lt;value&gt;</b></p>
<p>exclude k-mers occurring less than &lt;value&gt; times</p>
<p><b>-cx&lt;value&gt;</b></p>
<p>exclude k-mers occurring more of than &lt;value&gt; times</p>
<p>For output there are additional parameters:</p>
<p><b>-ci&lt;value&gt;</b></p>
<p>exclude k-mers occurring less than &lt;value&gt; times</p>
<p><b>-cx&lt;value&gt;</b></p>
<p>exclude k-mers occurring more of than &lt;value&gt; times</p>
<p><b>-cs&lt;value&gt;</b></p>
<p>maximal value of a counter</p> <h2>EXAMPLE</h2> <pre>kmc -k28 file1.fastq kmers1 tmp
kmc -k28 file2.fastq kmers2 tmp
kmc_tools intersect kmers1 -ci10 -cx200 kmers2 -ci4 -cx100 kmers1_kmers2_intersect -ci20 -cx150</pre> <h2>AUTHOR</h2>
<p>KMC was originally written by:</p>

<p>•Sebastian Deorowicz (<i></i> &lt;sebastian.deorowicz@polsl.pl&gt;)</p>

<p>•Marek Kokot</p>

<p>•Szymon Grabowski</p>

<p>•Agnieszka Debudaj-Grabysz</p> <h2>COPYING</h2>
<p>KMC is a free software distributed under GNU GPL3 licence for academic, research, and commercial use.</p>
