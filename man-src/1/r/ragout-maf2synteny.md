---
title: "ragout-maf2synteny(1)"
name: "ragout-maf2synteny"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ragout-maf2synteny/"
description: "ragout-maf2synteny – Reference-Assisted Genome Ordering UTility"
---

<p>ragout-maf2synteny – Reference-Assisted Genome Ordering UTility</p> <h2>SYNOPSIS</h2>
<pre><code>maf2synteny [-o out_dir] [-s simpl_params] [-m block_sizes] maf_file</code></pre><h2>OPTIONS</h2> <h3>positional arguments:</h3>
<dl> 
<dt>maf_file</dt> 
<dd>path to maf file</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-o</b> out_dir</dt> 
<dd>path to the output directory [default = .]</dd>
</dl>
<p><b>-s</b> simpl_params path to a file with custom simplification parameters [default = not set]</p>
<dl> 
<dt><b>-b</b> block_sizes</dt> 
<dd>comma-separated list of synteny block scales [default = 5000]</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
