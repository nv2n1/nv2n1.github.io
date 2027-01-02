---
title: "last-dotplot(1)"
name: "last-dotplot"
section: "1"
letter: "l"
url: "/docs/linux/man/1-last-dotplot/"
description: "last-dotplot – make a dotplot, a.k.a. Oxford Grid, of alignments in LAST tabular format"
---

<p>last-dotplot – make a dotplot, a.k.a. Oxford Grid, of alignments in LAST tabular format</p> <h2>SYNOPSIS</h2>
<pre><code>last-dotplot --help
last-dotplot [options] maf-or-psl-or-tab-alignments
last-dotplot [options] maf-or-psl-or-tab-alignments dotplot.png|gif|...</code></pre><h2>DESCRIPTION</h2>
<p>Draw a dotplot of pair-wise sequence alignments.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show progress messages &amp; data about the plot</dd> 
<dt><b>-x</b> INT, <b>--width</b>=<i>INT</i></dt> 
<dd>maximum width in pixels (default: 1000)</dd> 
<dt><b>-y</b> INT, <b>--height</b>=<i>INT</i></dt> 
<dd>maximum height in pixels (default: 1000)</dd> 
<dt><b>-m</b> M, <b>--maxseqs</b>=<i>M</i></dt> 
<dd>maximum number of horizontal or vertical sequences (default=100)</dd> 
<dt><b>-1</b> PATTERN, <b>--seq1</b>=<i>PATTERN</i></dt> 
<dd>which sequences to show from the 1st genome</dd> 
<dt><b>-2</b> PATTERN, <b>--seq2</b>=<i>PATTERN</i></dt> 
<dd>which sequences to show from the 2nd genome</dd> 
<dt><b>--alignments</b>=<i>FILE</i></dt> 
<dd>secondary alignments</dd> 
<dt><b>--sort1</b>=<i>N</i></dt> 
<dd>genome1 sequence order: 0=input order, 1=name order, 2=length order, 3=alignment order (default=1)</dd> 
<dt><b>--sort2</b>=<i>N</i></dt> 
<dd>genome2 sequence order: 0=input order, 1=name order, 2=length order, 3=alignment order (default=1)</dd> 
<dt><b>--strands1</b>=<i>N</i></dt> 
<dd>genome1 sequence orientation: 0=forward orientation, 1=alignment orientation (default=0)</dd> 
<dt><b>--strands2</b>=<i>N</i></dt> 
<dd>genome2 sequence orientation: 0=forward orientation, 1=alignment orientation (default=0)</dd> 
<dt><b>--max-gap1</b>=<i>FRAC</i></dt> 
<dd>maximum unaligned (end,mid) gap in genome1: fraction of aligned length (default=1,4)</dd> 
<dt><b>--max-gap2</b>=<i>FRAC</i></dt> 
<dd>maximum unaligned (end,mid) gap in genome2: fraction of aligned length (default=1,4)</dd> 
<dt><b>--pad</b>=<i>FRAC</i></dt> 
<dd>pad length when cutting unaligned gaps: fraction of aligned length (default=0.04)</dd> 
<dt><b>-j</b> N, <b>--join</b>=<i>N</i></dt> 
<dd>join: 0=nothing, 1=alignments adjacent in genome1, 2=alignments adjacent in genome2 (default=0)</dd> 
<dt><b>--border-pixels</b>=<i>INT</i></dt> 
<dd>number of pixels between sequences (default=1)</dd> 
<dt><b>-a</b> FILE, <b>--bed1</b>=<i>FILE</i>, <b>--rmsk1</b>=<i>FILE</i>, <b>--genePred1</b>=<i>FILE</i>, <b>--gap1</b>=<i>FILE</i></dt> 
<dd>read genome1 annotations</dd> 
<dt><b>-b</b> FILE, <b>--bed2</b>=<i>FILE</i>, <b>--rmsk2</b>=<i>FILE</i>, <b>--genePred2</b>=<i>FILE</i>, <b>--gap2</b>=<i>FILE</i></dt> 
<dd>read genome2 annotations</dd>
<dd>Text options:</dd></dl>
<dl> 
<dt><b>-f</b> FILE, <b>--fontfile</b>=<i>FILE</i></dt> 
<dd>TrueType or OpenType font file</dd> 
<dt><b>-s</b> SIZE, <b>--fontsize</b>=<i>SIZE</i></dt> 
<dd>TrueType or OpenType font size (default: 14)</dd> 
<dt><b>--labels1</b>=<i>N</i></dt> 
<dd>genome1 labels: 0=name, 1=name:length, 2=name:start:length, 3=name:start-end (default=0)</dd> 
<dt><b>--labels2</b>=<i>N</i></dt> 
<dd>genome2 labels: 0=name, 1=name:length, 2=name:start:length, 3=name:start-end (default=0)</dd> 
<dt><b>--rot1</b>=<i>ROT</i></dt> 
<dd>text rotation for the 1st genome (default=h)</dd> 
<dt><b>--rot2</b>=<i>ROT</i></dt> 
<dd>text rotation for the 2nd genome (default=v)</dd>
<dd>Color options:</dd></dl>
<dl> 
<dt><b>-c</b> COLOR, <b>--forwardcolor</b>=<i>COLOR</i></dt> 
<dd>color for forward alignments (default: red)</dd> 
<dt><b>-r</b> COLOR, <b>--reversecolor</b>=<i>COLOR</i></dt> 
<dd>color for reverse alignments (default: blue)</dd> 
<dt><b>--border-color</b>=<i>COLOR</i></dt> 
<dd>color for pixels between sequences (default=black)</dd> 
<dt><b>--margin-color</b>=<i>COLOR</i></dt> 
<dd>margin color</dd> 
<dt><b>--exon-color</b>=<i>COLOR</i></dt> 
<dd>color for exons (default=PaleGreen)</dd> 
<dt><b>--cds-color</b>=<i>COLOR</i></dt> 
<dd>color for protein-coding regions (default=LimeGreen)</dd> 
<dt><b>--bridged-color</b>=<i>COLOR</i></dt> 
<dd>color for bridged gaps (default: yellow)</dd> 
<dt><b>--unbridged-color</b>=<i>COLOR</i></dt> 
<dd>color for unbridged gaps (default: orange)</dd>
</dl>
