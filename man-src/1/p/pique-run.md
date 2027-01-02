---
title: "pique-run(1)"
name: "pique-run"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pique-run/"
description: "pique-run – software pipeline for performing genome wide association studies"
---

<p>pique-run – software pipeline for performing genome wide association studies</p> <h2>SYNOPSIS</h2>
<pre><code>pique-run -i in_prefix [-n threads] [-o out_prefix] [-k kinship] [-c cov_file] -t transform</code></pre><h2>OPTIONS</h2> <h3>Mandatory parameters:</h3>
<p><b>-i</b> in_prefix: input prefix for .tped .tfam and .pheno files</p> <h3>Optional parameters:</h3>
<p><b>-n</b> threads: number of threads. Defaults to 1</p>
<p><b>-o</b> out_prefix: prefix for output files. Defaults to [input_prefix]</p>
<p><b>-k</b> kinship: method used to calculate kinship matrix. Either 'IBS' (default) or 'BN' methods</p>
<p><b>-c</b> cov_file: covariate file name</p>
<p><b>-t</b> transform: phenotype transformation (BC = Box-Cox, default = none)</p>
<p>More information about pique-run usage can be found in the PIQUE documentation</p> <h2>AUTHOR</h2>
<p>Tony Travis &lt;tony.travis@abdn.ac.uk&gt; and Alex Douglas &lt;a.douglas@abdn.ac.uk</p>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
