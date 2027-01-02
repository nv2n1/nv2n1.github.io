---
title: "VFDB_cdhit_to_csv(1)"
name: "vfdb_cdhit_to_csv"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfdb_cdhit_to_csv/"
description: "VFDB_cdhit_to_csv – Parse cdhit results"
---

<p>VFDB_cdhit_to_csv – Parse cdhit results</p> <h2>SYNOPSIS</h2>
<pre><code>VFDB_cdhit_to_csv [-h] --cluster_file CLUSTER_FILE --infile INFILE --outfile OUTFILE</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the SRST2 suite.</p>
<p>Output a comma-separated table of alleles, their inferred gene name (from annotation) and their 90% cluster from CD-HIT analysis</p> <h2>OPTIONS</h2> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--cluster_file</b> CLUSTER_FILE</dt> 
<dd>cd hit output file (.clstr)</dd> 
<dt><b>--infile</b> INFILE</dt> 
<dd>raw sequences file that was input to cdhit (fasta)</dd> 
<dt><b>--outfile</b> OUTFILE</dt> 
<dd>output file (csv)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
