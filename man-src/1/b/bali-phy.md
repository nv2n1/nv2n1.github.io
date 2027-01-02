---
title: "bali-phy(1)"
name: "bali-phy"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bali-phy/"
description: "bali-phy – Bayesian Inference of Alignment and Phylogeny"
---

<p><b>bali-phy</b> - Bayesian Inference of Alignment and Phylogeny</p> <h2>SYNOPSIS</h2>
<p>bali-phy sequence-file1 [sequence-file2 ...] [OPTIONS]</p><p>bali-phy help topic</p><h2>DESCRIPTION</h2>
<p><b>bali-phy</b> estimates multiple sequence alignments and evolutionary trees from DNA, amino acid, or codon sequences. BAli-Phy uses MCMC and Bayesian methods to estimate evolutionary trees, positive selection, and branch lengths while averaging over alternative alignments.</p>
<p>BAli-Phy can also estimate phylogenies from a fixed alignment (like MrBayes and BEAST) using substitution models like GTR+gamma. BAli-Phy automatically estimates relative rates for each gene.</p> <h2>GENERAL OPTIONS</h2>
<p>For each option below, more information is available by specifying the long form of the option as a help topic. For example: bali-phy help alphabet</p>
<dl> 
<dt><b>-h</b>, <b>–help</b>, <b>–help</b>=<i>topic</i></dt> 
<dd>Display a friendly help message. Specify <b>–help=advanced</b> or <b>–help=expert</b> to display more advanced options.</dd> 
<dt><b>-v</b>, <b>–version</b></dt> 
<dd>Print version information.</dd> 
<dt><b>-V</b>, <b>–verbose</b>, <b>–verbose</b> <i>NUM</i></dt> 
<dd>Print extra output to aid in trouble-shooting. If <i>NUM</i> is not specified the default is 1. Values from 2 to 4 increase the amount of information displayed.</dd> 
<dt><b>-t</b>, <b>–test</b></dt> 
<dd>Analyze the initial values and exit.</dd> 
<dt><b>-c</b> <i>filename</i>, <b>–config</b> <i>filename</i></dt> 
<dd>Read commands from <i>filename</i> before command line.</dd>
</dl> <h2>MCMC OPTIONS</h2>
<dl> 
<dt><b>-i</b> <i>NUM</i>, <b>–iterations</b> <i>NUM</i></dt> 
<dd>The number of iterations to run.</dd> 
<dt><b>-n</b> <i>STRING</i>, <b>–name</b> <i>STRING</i></dt> 
<dd>Name for the output directory to create.</dd> 
<dt><b>-x</b> <i>NUM</i>, <b>–subsample</b> <i>NUM</i></dt> 
<dd>Factor by which to subsample. This option should usually not be used.</dd> 
<dt><b>-s</b> <i>NUM</i>, <b>–seed</b> <i>NUM</i></dt> 
<dd>Random seed. Useful for replaying specific runs when trouble-shooting.</dd> 
<dt><b>-l</b> <i>arg</i>, <b>–log-format</b> <i>arg</i></dt> 
<dd>Log-format: tsv or json or tsv,json</dd>
</dl> <h2>PARAMETER OPTIONS</h2>
<dl> 
<dt><b>-T</b> <i>filename</i>, <b>–tree</b> <i>filename</i></dt> 
<dd>File with initial tree in Newick format or NEXUS format.</dd> 
<dt><b>-U</b>, <b>–unalign</b></dt> 
<dd>Unalign all variable-alignment partitions before starting MCMC instead using the supplied alignment as a starting value.</dd>
</dl> <h2>MODEL OPTIONS</h2>
<dl> 
<dt><b>-A</b> <i>alphabet</i>, <b>–alphabet</b> <i>alphabet</i></dt> 
<dd>The alphabet.</dd> 
<dt><b>-S</b> <i>model</i>, <b>–smodel</b> <i>model</i></dt> 
<dd>The substitution model.</dd> 
<dt><b>-I</b> <i>model</i>, <b>–imodel</b> <i>model</i></dt> 
<dd>The insertion-deletion model.</dd> 
<dt><b>-R</b> <i>arg</i>, <b>–scale</b> <i>arg</i></dt> 
<dd>Prior on the scale.</dd> 
<dt><b>-F</b> <i>arg</i>, <b>–fix</b> <i>arg</i></dt> 
<dd>Fix topology, tree, or alignment</dd> 
<dt><b>-L</b> <i>NUMS</i>, <b>–link</b> <i>NUMS</i></dt> 
<dd>Link partitions. Takes a comma-separated list of numbers indicating partitions. For example --link 1,2,3.</dd> 
<dt><b>–variables</b> <i>arg</i></dt> 
<dd>Variable definitions</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>bali-phy dna.fasta --smodel gtr</dt> 
<dd>Analyze sequences in <i>dna.fasta</i> under the GTR model.</dd> 
<dt>bali-phy dna.fasta -S gtr -I none</dt> 
<dd>Perform a traditional fixed-alignment analysis with gaps treated as missing data.</dd> 
<dt>bali-phy dna.fasta amino.fasta codons.fasta -S 1:gtr -S 2:lg08 -S 3:gy94</dt> 
<dd>Perform an analysis of 3 genes where each gene has a different substitution mode. The sequence names in all three files must be the same.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>SEE ALSO</h2>
<p>bp-analyze</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
