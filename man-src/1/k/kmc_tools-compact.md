---
title: "kmc_tools-compact(1)"
name: "kmc_tools-compact"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmc_tools-compact/"
description: "kmc_tools-compact – remove counters of k-mers"
---

<p>kmc_tools-compact – remove counters of k-mers</p> <h2>SYNOPSIS</h2>
<pre><code>kmc_tools compact &lt;inputdb&gt; [input_params] &lt;output&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command removes counters from the database and stores only k-mers.</p> <h2>OPTIONS</h2>
<p>For each input there are additional parameters:</p>
<p><b>-ci&lt;value&gt;</b></p>
<p>exclude k-mers occurring less than &lt;value&gt; times</p>
<p><b>-cx&lt;value&gt;</b></p>
<p>exclude k-mers occurring more of than &lt;value&gt; times</p> <h2>EXAMPLE</h2> <pre>kmc_tools compact wy_kmc2 -ci3 -cx1000 wy_kmc1</pre> <h2>AUTHOR</h2>
<p>KMC was originally written by:</p>

<p>•Sebastian Deorowicz (<i></i> &lt;sebastian.deorowicz@polsl.pl&gt;)</p>

<p>•Marek Kokot</p>

<p>•Szymon Grabowski</p>

<p>•Agnieszka Debudaj-Grabysz</p> <h2>COPYING</h2>
<p>KMC is a free software distributed under GNU GPL3 licence for academic, research, and commercial use.</p>
