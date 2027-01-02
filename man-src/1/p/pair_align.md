---
title: "pair_align(1)"
name: "pair_align"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pair_align/"
description: "pair_align – Pairwise alignment"
---

<p>pair_align – Pairwise alignment</p> <h2>SYNOPSIS</h2>
<pre><code>pair_align [OPTIONS] -s IN</code></pre><h2>DESCRIPTION</h2>
<p>The program allows one to align two sequences using dyamic programming alignment algorithms while tweaking various parameters.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h3>Main Options:</h3>
<dl> 
<dt><b>-s</b>, <b>--seq</b> <i>INPUT_FILE</i></dt> 
<dd>FASTA file with two sequences. Valid filetypes are: <i>.frn</i>, <i>.fna</i>, <i>.ffn</i>, <i>.fasta</i>, <i>.fas</i>, <i>.faa</i>, and <i>.fa</i>.</dd> 
<dt><b>-a</b>, <b>--alphabet</b> <i>STRING</i></dt> 
<dd>Sequence alphabet. One of <i>protein</i>, <i>dna</i>, <i>rna</i>, and <i>text</i>. Default: <i>protein</i>.</dd> 
<dt><b>-m</b>, <b>--method</b> <i>STRING</i></dt> 
<dd>DP alignment method: Needleman-Wunsch, Gotoh, Smith-Waterman, Longest Common Subsequence One of <i>nw</i>, <i>gotoh</i>, <i>sw</i>, and <i>lcs</i>. Default: <i>gotoh</i>.</dd> 
<dt><b>-o</b>, <b>--outfile</b> <i>OUTPUT_FILE</i></dt> 
<dd>Output filename. Valid filetypes are: <i>.msf</i>, <i>.frn</i>, <i>.fna</i>, <i>.ffn</i>, <i>.fasta</i>, <i>.fas</i>, <i>.faa</i>, and <i>.fa</i>. Default: <i>out.fasta</i>.</dd>
</dl> <h3>Scoring Options:</h3>
<dl> 
<dt><b>-g</b>, <b>--gop</b> <i>INTEGER</i></dt> 
<dd>Gap open penalty. Default: <i>-11</i>.</dd> 
<dt><b>-e</b>, <b>--gex</b> <i>INTEGER</i></dt> 
<dd>Gap extension penalty. Default: <i>-1</i>.</dd> 
<dt><b>-ma</b>, <b>--matrix</b> <i>STRING</i></dt> 
<dd>Score matrix.</dd> 
<dt><b>-ms</b>, <b>--msc</b> <i>INTEGER</i></dt> 
<dd>Match score. Default: <i>5</i>.</dd> 
<dt><b>-mm</b>, <b>--mmsc</b> <i>INTEGER</i></dt> 
<dd>Mismatch penalty. Default: <i>-4</i>.</dd>
</dl> <h3>Banded Alignment Options:</h3>
<dl> 
<dt><b>-lo</b>, <b>--low</b> <i>INTEGER</i></dt> 
<dd>Lower diagonal.</dd> 
<dt><b>-hi</b>, <b>--high</b> <i>INTEGER</i></dt> 
<dd>Upper diagonal.</dd>
</dl> <h3>DP Matrix Configuration Options:</h3>
<dl> 
<dt><b>-c</b>, <b>--config</b> <i>STRING</i></dt> 
<dd>Alignment configuration. One of <i>ffff</i>, <i>ffft</i>, <i>fftf</i>, <i>fftt</i>, <i>ftff</i>, <i>ftft</i>, <i>fttf</i>, <i>fttt</i>, <i>tfff</i>, <i>tfft</i>, <i>tftf</i>, <i>tftt</i>, <i>ttff</i>, <i>ttft</i>, <i>tttf</i>, and <i>tttt</i>.</dd>
</dl> <h2>ALIGNMENT CONFIGURATION</h2>
<p>The alignment configuration is a string of four characters, each being either t or f. All combinations are allowed. The meaning is as follows.</p>
<dl> 
<dt>tfff</dt> 
<dd>First row initialized with 0s.</dd> 
<dt>ftff</dt> 
<dd>First column initialized with 0s.</dd> 
<dt>fftf</dt> 
<dd>Search last column for maximum.</dd> 
<dt>ffft</dt> 
<dd>Search last row for maximum.</dd>
</dl>
