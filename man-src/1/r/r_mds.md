---
title: "R_mds(1)"
name: "r_mds"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r_mds/"
description: "R_mds – project distance matrix into lower number of dimensions"
---

<p>R_mds – project distance matrix into lower number of dimensions</p> <h2>SYNOPSIS</h2>
<pre><code>R_mds -k &lt;filtered_kmers.txt&gt; -p &lt;pheno_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Projects distance matrix into lower number of dimensions Requires R and rhdf5 to be installed, see github wiki for more details</p> <h2>OPTIONS</h2> <h3>Required</h3>
<dl> 
<dt><b>-d</b>, <b>--dist</b></dt> 
<dd>Distance matrix output by kmds</dd> 
<dt><b>-p</b>, <b>--pheno</b></dt> 
<dd>Phenotype file used by seer</dd>
</dl> <h3>Optional</h3>
<dl> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>Output prefix (default 'all_structure')</dd> 
<dt><b>--pc</b></dt> 
<dd>Number of dimensions to project into (default 3)</dd> 
<dt><b>-R</b></dt> 
<dd>R executable (default 'which R')</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays this message</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
