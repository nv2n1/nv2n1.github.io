---
title: "prank(1)"
name: "prank"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prank/"
description: "prank – Computes probabilistic multiple sequence alignments"
---

<p>prank – Computes probabilistic multiple sequence alignments</p> <h2>SYNOPSIS</h2>
<p>prank sequence_file</p><p>prank [optional parameters] -d=sequence_file [optional parameters]</p><h2>DESCRIPTION</h2>
<p>The Probabilistic Alignment Kit (PRANK) is a probabilistic multiple alignment program for DNA, codon and amino-acid sequences. It's based on a novel algorithm that treats insertions correctly and avoids over-estimation of the number of deletion events.</p>
<p>In addition, PRANK borrows ideas from maximum likelihood methods used in phylogenetics and correctly takes into account the evolutionary distances between sequences. Lastly, PRANK allows for defining a potential structure for sequences to be aligned and then, simultaneously with the alignment, predicts the locations of structural units in the sequences.</p> <h2>OPTIONS</h2> <h3>INPUT/OUTPUT PARAMETERS</h3>
<dl> 
<dt><b>-d=</b><b><i>sequence_file</i></b></dt> 
<dd>The input sequence file in FASTA format.</dd> 
<dt><b>-t=</b><b><i>tree_file</i></b></dt> 
<dd>The tree file to use. If unset, an appriximated NJ tree is generated.</dd> 
<dt><b>-o=</b><b><i>output_file</i></b></dt> 
<dd>Set the name of the output file. If unset, <i>output_file</i> is set to <b>output</b>.</dd> 
<dt><b>-f=</b><b><i>output_format</i></b></dt> 
<dd>Set the output format. <i>output_format</i> can be one of <b>fasta</b> (default), <b>phylipi</b>, <b>phylips</b>, <b>paml</b>, or <b>nexus</b>.</dd> 
<dt><b>-m=</b><b><i>model_file</i></b></dt> 
<dd>The model file to use. If unset, <i>model_file</i> is set to <b>HKY2/WAG</b>.</dd> 
<dt><b>-support</b></dt> 
<dd>Compute posterior support.</dd> 
<dt><b>-showxml</b></dt> 
<dd>Output alignment xml-file.</dd> 
<dt><b>-showtree</b></dt> 
<dd>Output alignment guidetree.</dd> 
<dt><b>-showanc</b></dt> 
<dd>Output ancestral sequences.</dd> 
<dt><b>-showall</b></dt> 
<dd>Output all of these.</dd> 
<dt><b>-noanchors</b></dt> 
<dd>Do not use Exonerate anchoring. (Exonerate to be installed separately.)</dd> 
<dt><b>-nomafft</b></dt> 
<dd>Do not use MAFFT for guide tree. (MAFFT to be installed separately.)</dd> 
<dt><b>-njtree</b></dt> 
<dd>Estimate tree from an input alignment (and realign).</dd> 
<dt><b>-shortnames</b></dt> 
<dd>Truncate names at first space character.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Reduce output.</dd>
</dl> <h3>ALIGNMENT MERGE</h3>
<dl> 
<dt><b>-d1=</b><b><i>alignment_file</i></b></dt> 
<dd>The first input alignment file in FASTA format.</dd> 
<dt><b>-d2=</b><b><i>alignment_file</i></b></dt> 
<dd>The second input alignment file in FASTA format.</dd> 
<dt><b>-t1=</b><b><i>tree_file</i></b></dt> 
<dd>The tree file for the first alignment. If unset, an appriximated NJ tree is generated.</dd> 
<dt><b>-t2=</b><b><i>tree_file</i></b></dt> 
<dd>The tree file for the second alignment. If unset, an appriximated NJ tree is generated.</dd>
</dl> <h3>MODEL PARAMETERS</h3>
<dl> 
<dt><b>-F</b>, <b>+F</b></dt> 
<dd>Force insertions to be always skipped.</dd> 
<dt><b>-gaprate=</b><b><i>#</i></b></dt> 
<dd>Set the gap opening rate. The default is <b>0.025</b> for DNA and <b>0.005</b> for proteins.</dd> 
<dt><b>-gapext=</b><b><i>#</i></b></dt> 
<dd>Set the gap extension probability. The default is <b>0.75</b> for DNA and <b>0.5</b> for proteins.</dd> 
<dt><b>-codon</b></dt> 
<dd>Use empirical codon model for coding DNA.</dd> 
<dt><b>-DNA</b>, <b>-protein</b></dt> 
<dd>Use DNA or protein model, respectively. Disables auto-detection of model.</dd> 
<dt><b>-termgap</b></dt> 
<dd>Penalise terminal gaps normally.</dd> 
<dt><b>-nomissing</b></dt> 
<dd>No missing data. Use <b>-F</b> for terminal gaps.</dd> 
<dt><b>-keep</b></dt> 
<dd>Do not remove gaps from pre-aligned sequences.</dd>
</dl> <h3>OTHER PARAMETERS</h3>
<dl> 
<dt><b>-iterate=#</b></dt> 
<dd>Rounds of re-alignment iteration; by default, iterate five times and keep the best result.</dd> 
<dt><b>-once</b></dt> 
<dd>Run only once. Same as -iterate=1.</dd> 
<dt><b>-prunetree</b></dt> 
<dd>Prune guide tree branches with no sequence data.</dd> 
<dt><b>-prunedata</b></dt> 
<dd>Prune sequence data with no guide tree leaves.</dd> 
<dt><b>-uselogs</b></dt> 
<dd>Slower but should work for a greater number of sequences.</dd> 
<dt><b>-translate</b></dt> 
<dd>Translate input data to protein sequences.</dd> 
<dt><b>-mttranslate</b></dt> 
<dd>Translate input data to protein sequencess using mt table.</dd> 
<dt><b>-convert</b></dt> 
<dd>Do not align, just convert to a different format.</dd> 
<dt><b>-dna=</b><b><i>dna_sequence_file</i></b></dt> 
<dd>DNA sequence file for backtranslation of protein alignment.</dd> 
<dt><b>-help</b></dt> 
<dd>Show an extended help page with more options.</dd> 
<dt><b>-version</b></dt> 
<dd>Show version and check for updates.</dd>
</dl> <h2>AUTHORS</h2>
<p><b>prank</b> was written by Ari Loytynoja.</p>
<p>This manual page was originally written by Manuel Prinz &lt;manuel@debian.org&gt; for the Debian project (and may be used by others).</p>
