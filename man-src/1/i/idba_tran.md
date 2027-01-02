---
title: "idba_tran(1)"
name: "idba_tran"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idba_tran/"
description: "idba_tran – Iterative de Bruijn Graph Assembler for next-generation transcriptome sequencing data."
---

<p>idba_tran – Iterative de Bruijn Graph Assembler for next-generation transcriptome sequencing data.</p> <h2>SYNOPSIS</h2>
<pre><code>idba_tran -r read.fa -o output_dir</code></pre><h2>DESCRIPTION</h2>
<p>IDBA-Tran - Iterative de Bruijn Graph Assembler for next-generation transcriptome sequencing data.</p> <h3>Allowed Options:</h3>
<dl> 
<dt><b>-o</b>, <b>--out</b> arg (=out)</dt> 
<dd>output directory</dd> 
<dt><b>-r</b>, <b>--read</b> arg</dt> 
<dd>fasta read file (&lt;=128)</dd> 
<dt><b>-l</b>, <b>--long_read</b> arg</dt> 
<dd>fasta long read file (&gt;128)</dd> 
<dt><b>--mink</b> arg (=20)</dt> 
<dd>minimum k value (&lt;=124)</dd> 
<dt><b>--maxk</b> arg (=60)</dt> 
<dd>maximum k value (&lt;=124)</dd> 
<dt><b>--step</b> arg (=10)</dt> 
<dd>increment of k-mer of each iteration</dd> 
<dt><b>--inner_mink</b> arg (=10)</dt> 
<dd>inner minimum k value</dd> 
<dt><b>--inner_step</b> arg (=5)</dt> 
<dd>inner increment of k-mer</dd> 
<dt><b>--prefix</b> arg (=3)</dt> 
<dd>prefix length used to build sub k-mer table</dd> 
<dt><b>--min_count</b> arg (=2)</dt> 
<dd>minimum multiplicity for filtering k-mer when building the graph</dd> 
<dt><b>--min_support</b> arg (=1)</dt> 
<dd>minimum supoort in each iteration</dd> 
<dt><b>--num_threads</b> arg (=0)</dt> 
<dd>number of threads</dd> 
<dt><b>--seed_kmer</b> arg (=30)</dt> 
<dd>seed kmer size for alignment</dd> 
<dt><b>--min_contig</b> arg (=200)</dt> 
<dd>minimum size of contig</dd> 
<dt><b>--min_transcript</b> arg (=300)</dt> 
<dd>minimum size of transcript</dd> 
<dt><b>--similar</b> arg (=0.95)</dt> 
<dd>similarity for alignment</dd> 
<dt><b>--max_mismatch</b> arg (=3)</dt> 
<dd>max mismatch of error correction</dd> 
<dt><b>--no_local</b></dt> 
<dd>do not use local assembly</dd> 
<dt><b>--no_coverage</b></dt> 
<dd>do not iterate on coverage</dd> 
<dt><b>--no_correct</b></dt> 
<dd>do not do correction</dd> 
<dt><b>--pre_correction</b></dt> 
<dd>perform pre-correction before assembly</dd> 
<dt><b>--max_isoforms</b> arg (=3)</dt> 
<dd>maximum number of isoforms</dd> 
<dt><b>--max_component_size</b> arg (=30)</dt> 
<dd>maximum size of components</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
