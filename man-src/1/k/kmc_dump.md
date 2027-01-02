---
title: "kmc_dump(1)"
name: "kmc_dump"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmc_dump/"
description: "kmc_dump – list k-mers from kmc-generated database"
---

<p>kmc_dump – list k-mers from kmc-generated database</p> <h2>DESCRIPTION</h2>
<p>KMC's end product is a database of k-mers stored in compact binary form. The kmc_dump program allows the production of a textual list of k-mers together with their counters for the analysis ran</p> <h2>SYNOPSIS</h2>
<pre><code>kmc_dump [options] &lt;kmc_database&gt; &lt;output_file&gt;</code></pre><h2>OPTIONS</h2>
<p><b>-ci</b>&lt;value&gt; - exclude k-mers occurring less than &lt;value&gt; times</p>
<p><b>-cx</b>&lt;value&gt; - exclude k-mers occurring more of than &lt;value&gt; times</p>
<p>Parameters:</p>
<p>&lt;kmc_database&gt; - kmer_counter's output</p> <h2>AUTHOR</h2>
<p>kmc_dump was originally written by:</p>
<p>Sebastian Deorowicz (sebastian.deorowicz@polsl.pl)</p>
<p>Marek Kokot</p>
<p>Szymon Grabowski</p>
<p>Agnieszka Debudaj-Grabysz</p>
 <h2>COPYING</h2>
<p>KMC is a free software distributed under GNU GPL3 licence for academic, research, and commercial use.</p>
