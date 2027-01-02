---
title: "kmc_tools-sort(1)"
name: "kmc_tools-sort"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmc_tools-sort/"
description: "kmc_tools-sort – sort KMC databases"
---

<p>kmc_tools-sort – sort KMC databases</p> <h2>SYNOPSIS</h2>
<pre><code>kmc_tools sort &lt;inputdb&gt; [input_params] &lt;output&gt; [output_params]</code></pre><h2>DESCRIPTION</h2>
<p>Converts database produced by KMC2.x to KMC1.x database format (which contains k-mers in sorted order)</p> <h2>OPTIONS</h2>
<p>For each input there are additional parameters:</p>
<p><b>-ci&lt;value&gt;</b></p>
<p>exclude k-mers occurring less than &lt;value&gt; times</p>
<p><b>-cx&lt;value&gt;</b></p>
<p>exclude k-mers occurring more of than &lt;value&gt; times</p>
<p>For output there are additional parameters:</p>
<p><b>-cs&lt;value&gt;</b></p>
<p>maximal value of a counter</p> <h2>EXAMPLE</h2> <pre>kmc_tools sort wy_kmc2 -ci3 -cx1000 wy_kmc1 -cs255</pre> <h2>AUTHOR</h2>
<p>KMC was originally written by:</p>

<p>•Sebastian Deorowicz (<i></i> &lt;sebastian.deorowicz@polsl.pl&gt;)</p>

<p>•Marek Kokot</p>

<p>•Szymon Grabowski</p>

<p>•Agnieszka Debudaj-Grabysz</p> <h2>COPYING</h2>
<p>KMC is a free software distributed under GNU GPL3 licence for academic, research, and commercial use.</p>
