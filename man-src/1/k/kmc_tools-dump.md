---
title: "kmc_tools-dump(1)"
name: "kmc_tools-dump"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmc_tools-dump/"
description: "kmc_tools-dump – dump k-mers and counters to text file"
---

<p>kmc_tools-dump – dump k-mers and counters to text file</p> <h2>SYNOPSIS</h2>
<pre><code>kmc_tools dump [dump_params] &lt;inputdb&gt; [input_params] &lt;output&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command produces a text dump of the KMC database.</p> <h2>OPTIONS</h2>
<p>For each input there are additional parameters:</p>
<p><b>-ci&lt;value&gt;</b></p>
<p>exclude k-mers occurring less than &lt;value&gt; times</p>
<p><b>-cx&lt;value&gt;</b></p>
<p>exclude k-mers occurring more of than &lt;value&gt; times</p>
<p>Dump operation parameters:</p>
<p><b>-s</b></p>
<p>sorted output</p> <h2>EXAMPLE</h2> <pre>kmc_tools dump wy_kmc2 -ci3 -cx1000 dump.txt</pre> <h2>AUTHOR</h2>
<p>KMC was originally written by:</p>

<p>•Sebastian Deorowicz (<i></i> &lt;sebastian.deorowicz@polsl.pl&gt;)</p>

<p>•Marek Kokot</p>

<p>•Szymon Grabowski</p>

<p>•Agnieszka Debudaj-Grabysz</p> <h2>COPYING</h2>
<p>KMC is a free software distributed under GNU GPL3 licence for academic, research, and commercial use.</p>
