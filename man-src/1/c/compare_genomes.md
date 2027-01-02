---
title: "compare_genomes(1)"
name: "compare_genomes"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compare_genomes/"
description: "compare_genomes.py – find methylation in nanopore reads"
---

<p>compare_genomes.py – find methylation in nanopore reads</p> <h2>DESCRIPTION</h2>
<p>usage: compare_genomes.py [-h] <b>--bed1</b> BED1 <b>--bed2</b> BED2 [-g GENOME_ALIGNMENT]</p>
<dl> 
 
<dd>[-v]</dd>
</dl>
<p>Compare methylation between two genomes by probabilities of methylation for aligned positions</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--bed1</b> BED1</dt> 
<dd>bed file 1 with verbose output from make_bed.py</dd> 
<dt><b>--bed2</b> BED2</dt> 
<dd>bed file 2 with verbose output from make_bed.py</dd> 
<dt><b>-g</b> GENOME_ALIGNMENT, <b>--genome_alignment</b> GENOME_ALIGNMENT</dt> 
<dd>an xmfa file from mauve (if absent, alignments assumed to be to the same reference genome)</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version</dd>
</dl>
