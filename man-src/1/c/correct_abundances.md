---
title: "correct_abundances(1)"
name: "correct_abundances"
section: "1"
letter: "c"
url: "/docs/linux/man/1-correct_abundances/"
description: "correct_abundances – run the genome abundance similarity correction step"
---

<p>correct_abundances – run the genome abundance similarity correction step</p> <h2>SYNOPSIS</h2>
<pre><code>correct_abundances NAMES</code></pre><h2>DESCRIPTION</h2>
<p>Run the similarity correction step.</p>
<p>Note: Although it is possible to run the read mappers by hand or to create the similarity matrix manually, we strongly recommend to use the provided Python scripts 'run_mappers.py' and 'create_similarity_matrix.py'.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>NAMES</i>:</dt> 
<dd>Filename of the names file; the plain text names file should contain one name per line. The name is used as identifier in the whole algorithm.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-m</b> SMAT, <b>--similarity-matrix</b>=<i>SMAT</i></dt> 
<dd>Path to similarity matrix file. The similarity matrix must be created with the same NAMES file. [default: ./similarity_matrix.npy]</dd> 
<dt><b>-s</b> SAM, <b>--samfiles</b>=<i>SAM</i></dt> 
<dd>Pattern pointing to the SAM files created by the mapper. Placeholder for the name is &quot;%s&quot;. [default: ./SAM/%s.sam]</dd> 
<dt><b>-b</b> BOOT, <b>--bootstrap-samples</b>=<i>BOOT</i></dt> 
<dd>Set the number of bootstrap samples. Use 1 to disable bootstrapping [default: 100]</dd> 
<dt><b>-o</b> OUT, <b>--output</b>=<i>OUT</i></dt> 
<dd>Plain text output file containing the results. [default: ./results.txt]</dd>
</dl>
