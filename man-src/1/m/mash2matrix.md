---
title: "mash2matrix(1)"
name: "mash2matrix"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mash2matrix/"
description: "mash2matrix – create all pairwise distances between samples"
---

<p>mash2matrix – create all pairwise distances between samples</p> <h2>SYNOPSIS</h2>
<pre><code>mash2matrix &lt;matrix_in&gt; &gt; all_distances.csv</code></pre><h2>DESCRIPTION</h2>
<p>Uses mash (http://mash.readthedocs.io/) to create all pairwise distances between samples.</p>
<p>NB: the input to mash should be the same order as the .pheno file generate &lt;assemblies.fa&gt; with:</p>
<dl> 
 
<dd>cut <b>-f</b> 1 metadata.pheno | tr ' <p>' ' '</p> </dd>
</dl>
<p>Then run</p>
<dl> 
 
<dd>mash sketch <b>-o</b> reference &lt;assemblies.fa&gt;</dd> 
 
<dd>mash dist reference.msh reference.msh &gt; mash_distances.txt</dd> 
 
<dd>mash2matrix mash_distances.txt &gt; all_distances.csv</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
