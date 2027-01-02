---
title: "simkaMin(1)"
name: "simkamin"
section: "1"
letter: "s"
url: "/docs/linux/man/1-simkamin/"
description: "simkaMin – comparative metagenomics method dedicated to NGS datasets"
---

<p>simkaMin – comparative metagenomics method dedicated to NGS datasets</p> <h2>DESCRIPTION</h2> <h3>[main options]:</h3>
<dl> 
<dt><b>-in</b></dt> 
<dd>(1 arg) : input file of datasets. One sample per line: id1: filename1...</dd> 
<dt><b>-out</b></dt> 
<dd>(1 arg) : output directory for result files (distance matrices) [Default: ./simka_results]</dd> 
<dt><b>-seed</b></dt> 
<dd>(1 arg) : seed used for random k-mer selection [Default: 100]</dd> 
<dt><b>-bin</b></dt> 
<dd>(1 arg) : path to simkaMinCore program (to be specified if not in PATH, or not in standard installation directory &lt;simkaDir&gt;/build/bin/simkaMinCore)</dd>
</dl> <h3>[core options]:</h3>
<dl> 
<dt><b>-nb-cores</b></dt> 
<dd>(1 arg) : number of cores [Default: 0]</dd> 
<dt><b>-max-memory</b></dt> 
<dd>(1 arg) : max memory (MB) [Default: 8000]</dd>
</dl> <h3>[k-mer options]:</h3>
<dl> 
<dt><b>-kmer-size</b></dt> 
<dd>(1 arg) : size of a kmer [Default: 21]</dd> 
<dt><b>-nb-kmers</b></dt> 
<dd>(1 arg) : number of kmers used to compute distances [Default: 1000000]</dd> 
<dt><b>-filter</b></dt> 
<dd>(0 arg) : filter out k-mer seen one time (potentially erroneous)</dd>
</dl> <h3>[read options]:</h3>
<dl> 
<dt><b>-max-reads</b></dt> 
<dd>(1 arg) : maximum number of reads per sample to process [Default: 0]</dd> 
<dt><b>-min-read-size</b></dt> 
<dd>(1 arg) : minimal size a read should have to be kept [Default: 0]</dd> 
<dt><b>-min-shannon-index</b></dt> 
<dd>(1 arg) : minimal Shannon index a read should have to be kept. Float in [0,2] [Default: 0]</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Shayan Doust for the Debian distribution and can be used for any other usage of the program.</p>
