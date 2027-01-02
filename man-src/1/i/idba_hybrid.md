---
title: "idba_hybrid(1)"
name: "idba_hybrid"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idba_hybrid/"
description: "idba_hybrid – Iterative de Bruijn Graph Assembler for hybrid sequencing data."
---

<p>idba_hybrid – Iterative de Bruijn Graph Assembler for hybrid sequencing data.</p> <h2>SYNOPSIS</h2>
<pre><code>idba_hybrid -r read.fa -o output_dir [--reference ref.fa]</code></pre><h2>DESCRIPTION</h2>
<p>IDBA-Hybrid - Iterative de Bruijn Graph Assembler for hybrid sequencing data.</p> <h3>Allowed Options:</h3>
<dl> 
<dt><b>-o</b>, <b>--out</b> arg (=out)</dt> 
<dd>output directory</dd> 
<dt><b>-r</b>, <b>--read</b> arg</dt> 
<dd>fasta read file (&lt;=128)</dd> 
<dt><b>--read_level_2</b> arg</dt> 
<dd>paired-end reads fasta for second level scaffolds</dd> 
<dt><b>--read_level_3</b> arg</dt> 
<dd>paired-end reads fasta for third level scaffolds</dd> 
<dt><b>--read_level_4</b> arg</dt> 
<dd>paired-end reads fasta for fourth level scaffolds</dd> 
<dt><b>--read_level_5</b> arg</dt> 
<dd>paired-end reads fasta for fifth level scaffolds</dd> 
<dt><b>-l</b>, <b>--long_read</b> arg</dt> 
<dd>fasta long read file (&gt;128)</dd> 
<dt><b>--reference</b> arg</dt> 
<dd>reference genome</dd> 
<dt><b>--mink</b> arg (=20)</dt> 
<dd>minimum k value (&lt;=124)</dd> 
<dt><b>--maxk</b> arg (=100)</dt> 
<dd>maximum k value (&lt;=124)</dd> 
<dt><b>--step</b> arg (=20)</dt> 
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
<dt><b>--min_region</b> arg (=500)</dt> 
<dd>minimum size of region in reference genome</dd> 
<dt><b>--similar</b> arg (=0.95)</dt> 
<dd>similarity for alignment</dd> 
<dt><b>--max_mismatch</b> arg (=3)</dt> 
<dd>max mismatch of error correction</dd> 
<dt><b>--min_pairs</b> arg (=3)</dt> 
<dd>minimum number of pairs</dd> 
<dt><b>--max_gap</b> arg (=50)</dt> 
<dd>maximum gap in reference</dd> 
<dt><b>--no_local</b></dt> 
<dd>do not use local assembly</dd> 
<dt><b>--no_coverage</b></dt> 
<dd>do not iterate on coverage</dd> 
<dt><b>--no_correct</b></dt> 
<dd>do not do correction</dd> 
<dt><b>--pre_correction</b></dt> 
<dd>perform pre-correction before assembly</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
