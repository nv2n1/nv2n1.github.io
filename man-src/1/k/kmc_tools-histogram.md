---
title: "kmc_tools-histogram(1)"
name: "kmc_tools-histogram"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmc_tools-histogram/"
description: "kmc_tools-histogram – produce histogram of k-mer occurrences"
---

<p>kmc_tools-histogram – produce histogram of k-mer occurrences</p> <h2>SYNOPSIS</h2>
<pre><code>kmc_tools histogram &lt;inputdb&gt; [input_params] &lt;output&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command produces a histogram of k-mer occurrences.</p> <h2>OPTIONS</h2>
<p>For each input there are additional parameters:</p>
<p><b>-ci&lt;value&gt;</b></p>
<p>exclude k-mers occurring less than &lt;value&gt; times</p>
<p><b>-cx&lt;value&gt;</b></p>
<p>exclude k-mers occurring more of than &lt;value&gt; times</p> <h2>EXAMPLE</h2> <pre>kmc_tools histogram wy_kmc2 -ci3 -cx1000 histo.txt</pre> <h2>AUTHOR</h2>
<p>KMC was originally written by:</p>

<p>•Sebastian Deorowicz (<i></i> &lt;sebastian.deorowicz@polsl.pl&gt;)</p>

<p>•Marek Kokot</p>

<p>•Szymon Grabowski</p>

<p>•Agnieszka Debudaj-Grabysz</p> <h2>COPYING</h2>
<p>KMC is a free software distributed under GNU GPL3 licence for academic, research, and commercial use.</p>
