---
title: "seqan_tcoffee(1)"
name: "seqan_tcoffee"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seqan_tcoffee/"
description: "seqan_tcoffee – Multiple sequence alignment"
---

<p>seqan_tcoffee – Multiple sequence alignment</p> <h2>SYNOPSIS</h2>
<pre><code>seqan_tcoffee -s &lt;FASTA FILE&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>seqan2::T-Coffee is a multiple sequence alignment tool.</p>
<p>(c) Copyright 2009 by Tobias Rausch</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h3>Main Options::</h3>
<dl> 
<dt><b>-s</b>, <b>--seq</b> <i>INPUT_FILE</i></dt> 
<dd>Name of multi-fasta input file. Valid filetypes are: <i>.frn</i>, <i>.fna</i>, <i>.ffn</i>, <i>.fasta</i>, <i>.fas</i>, <i>.faa</i>, and <i>.fa</i>.</dd> 
<dt><b>-a</b>, <b>--alphabet</b> <i>STRING</i></dt> 
<dd>The used sequence alphabet. One of <i>protein</i>, <i>dna</i>, <i>rna</i>, and <i>iupac</i>. Default: <i>protein</i>.</dd> 
<dt><b>-o</b>, <b>--outfile</b> <i>OUTPUT_FILE</i></dt> 
<dd>Name of the output file. Valid filetypes are: <i>.msf</i>, <i>.frn</i>, <i>.fna</i>, <i>.ffn</i>, <i>.fasta</i>, <i>.fas</i>, <i>.faa</i>, and <i>.fa</i>. Default: <i>out.fasta</i>.</dd>
</dl> <h3>Segment Match Generation Options::</h3>
<dl> 
<dt><b>-m</b>, <b>--method</b> List of <i>STRING</i>'s</dt> 
<dd>Defines the generation method for matches. To select multiple generation methods recall this option with different arguments. One of <i>global</i>, <i>local</i>, <i>overlap</i>, and <i>lcs</i>. Default: <i>global</i> and <i>local</i>.</dd> 
<dt><b>-l</b>, <b>--libraries</b> List of <i>INPUT_FILE</i>'s</dt> 
<dd>Name of match file. To select multiple files recall this option with different arguments. Valid filetypes are: <i>.mums</i>, <i>.lib</i>, <i>.blast</i>, and <i>.aln</i>.</dd> 
<dt><b>-pa</b>, <b>--pairwise-alignment</b> <i>STRING</i></dt> 
<dd>Pairwise alignment method. Default: <i>unbanded</i> for usual alignments (&lt; 50 sequences), <i>banded</i> for deep alignments (&gt;= 50 sequences) One of <i>unbanded</i> and <i>banded</i>.</dd> 
<dt><b>-bw</b>, <b>--band-width</b> <i>INTEGER</i></dt> 
<dd>Band width. This option automatically select <i>banded</i> pairwise alignment (see <b>pa</b> for details) In range [2..inf]. Default: <i>60</i>.</dd>
</dl> <h3>Scoring Options::</h3>
<dl> 
<dt><b>-g</b>, <b>--gop</b> <i>INTEGER</i></dt> 
<dd>gap open penalty Default: <i>-13</i>.</dd> 
<dt><b>-e</b>, <b>--gex</b> <i>INTEGER</i></dt> 
<dd>gap extension penalty Default: <i>-1</i>.</dd> 
<dt><b>-ma</b>, <b>--matrix</b> <i>STRING</i></dt> 
<dd>score matrix Default: <i>Blosum62</i>.</dd> 
<dt><b>-ms</b>, <b>--msc</b> <i>INTEGER</i></dt> 
<dd>match score Default: <i>5</i>.</dd> 
<dt><b>-mm</b>, <b>--mmsc</b> <i>INTEGER</i></dt> 
<dd>mismatch penalty Default: <i>-4</i>.</dd>
</dl> <h3>Guide Tree Options::</h3>
<dl> 
<dt><b>-u</b>, <b>--usetree</b> <i>STRING</i></dt> 
<dd>Name of the file containing the <i>Newick Guide Tree</i>.</dd> 
<dt><b>-b</b>, <b>--build</b> <i>STRING</i></dt> 
<dd>Method to build the tree. Following methods are provided: <i>Neighbor-Joining</i> (<b>nj</b>), <i>UPGMA single linkage</i> (<b>min</b>), <i>UPGMA complete linkage</i> (<b>max</b>), <i>UPGMA average linkage</i> (<b>avg</b>), <i>UPGMA weighted average linkage</i> (<b>wavg</b>). <i>Neighbor-Joining</i> creates an unrooted tree, which we root at the last joined pair. One of <i>nj</i>, <i>min</i>, <i>max</i>, <i>avg</i>, and <i>wavg</i>. Default: <i>nj</i>.</dd>
</dl> <h3>Alignment Evaluation Options::</h3>
<dl> 
<dt><b>-i</b>, <b>--infile</b> <i>INPUT_FILE</i></dt> 
<dd>Name of the alignment file &lt;<i>FASTA FILE</i>&gt; Valid filetypes are: <i>.frn</i>, <i>.fna</i>, <i>.ffn</i>, <i>.fasta</i>, <i>.fas</i>, <i>.faa</i>, and <i>.fa</i>.</dd>
</dl>
