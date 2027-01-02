---
title: "kmc_tools-union(1)"
name: "kmc_tools-union"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmc_tools-union/"
description: "kmc_tools-union – calculate union of two KMC databases"
---

<p>kmc_tools-union – calculate union of two KMC databases</p> <h2>SYNOPSIS</h2>
<pre><code>kmc_tools union &lt;input1 [input1_params]&gt; &lt;input2 [input2_params]&gt; &lt;output [output_params]&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The output database will contain all k-mers present in both input sets. For the same k-mers in the first and the second input, the counter in the output is equal to the sum from both inputs.</p> <h2>OPTIONS</h2>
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
<p>maximal value of a counter</p> <h2>EXAMPLE</h2>
<p>kmc -k28 file1.fastq kmers1 tmp kmc -k28 file2.fastq kmers2 tmp kmc_tools union kmers1 -ci3 -cx70000 kmers2 kmers1_kmers2_union -cs65536</p> <h2>AUTHOR</h2>
<p>KMC was originally written by:</p>

<p>•Sebastian Deorowicz (<i></i> &lt;sebastian.deorowicz@polsl.pl&gt;)</p>

<p>•Marek Kokot</p>

<p>•Szymon Grabowski</p>

<p>•Agnieszka Debudaj-Grabysz</p> <h2>COPYING</h2>
<p>KMC is a free software distributed under GNU GPL3 licence for academic, research, and commercial use.</p>
