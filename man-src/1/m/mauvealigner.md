---
title: "mauveAligner(1)"
name: "mauvealigner"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mauvealigner/"
description: "mauveAligner – efficiently constructing multiple genome alignments"
---

<p>mauveAligner – efficiently constructing multiple genome alignments</p> <h2>SYNOPSIS</h2>
<pre><code>mauveAligner [options] &lt;seq1 filename&gt; &lt;sml1 filename&gt; ... &lt;seqN filename&gt; &lt;smlN filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The mauveAligner and progressiveMauve alignment algorithms have been implemented as command-line programs included with the downloadable Mauve software. When run from the command-line, these programs provide options not yet available in the graphical interface.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--output=</b>&lt;file&gt; Output file name.</dt> 
<dd>Prints to screen by default</dd> 
<dt><b>--mums</b> Find MUMs only, do not attempt to determine locally collinear blocks (LCBs)</dt> 
 
<dt><b>--no-recursion</b> Don't perform recursive anchor identification (implies <b>--no-gapped-alignment</b>)</dt> 
 
<dt><b>--no-lcb-extension</b> If determining LCBs, don't attempt to extend the LCBs</dt> 
 
<dt><b>--seed-size=</b>&lt;number&gt; Initial seed match size, default is log_2( average seq. length )</dt> 
 
<dt><b>--max-extension-iterations=</b>&lt;number&gt; Limit LCB extensions to this number of attempts, default is 4</dt> 
 
<dt><b>--eliminate-inclusions</b> Eliminate linked inclusions in subset matches.</dt> 
 
<dt><b>--weight=</b>&lt;number&gt; Minimum LCB weight in base pairs per sequence</dt> 
 
<dt><b>--match-input=</b>&lt;file&gt; Use specified match file instead of searching for matches</dt> 
 
<dt><b>--lcb-match-input</b> Indicates that the match input file contains matches that have been clustered into LCBs</dt> 
 
<dt><b>--lcb-input=</b>&lt;file&gt; Use specified lcb file instead of constructing LCBs (skips LCB generation)</dt> 
 
<dt><b>--scratch-path=</b>&lt;path&gt; For large genomes, use a directory for storage of temporary data. Should be given two or more times to with different paths.</dt> 
 
<dt><b>--id-matrix=</b>&lt;file&gt; Generate LCB stats and write them to the specified file</dt> 
 
<dt><b>--island-size=</b>&lt;number&gt; Find islands larger than the given number</dt> 
 
<dt><b>--island-output=</b>&lt;file&gt; Output islands the given file (requires <b>--island-size</b>)</dt> 
 
<dt><b>--backbone-size=</b>&lt;number&gt; Find stretches of backbone longer than the given number of b.p.</dt> 
 
<dt><b>--max-backbone-gap=</b>&lt;number&gt; Allow backbone to be interrupted by gaps up to this length in b.p.</dt> 
 
<dt><b>--backbone-output=</b>&lt;file&gt; Output islands the given file (requires <b>--island-size</b>)</dt> 
 
<dt><b>--coverage-output=</b>&lt;file&gt; Output a coverage list to the specified file (- for stdout)</dt> 
 
<dt><b>--repeats</b> Generates a repeat map. Only one sequence can be specified</dt> 
 
<dt><b>--output-guide-tree=</b>&lt;file&gt; Write out a guide tree to the designated file</dt> 
 
<dt><b>--collinear</b> Assume that input sequences are collinear--they have no rearrangements</dt> 

</dl> <h3>Gapped alignment controls:</h3>
<dl> 
<dt><b>--no-gapped-alignment</b> Don't perform a gapped alignment</dt> 
 
<dt><b>--max-gapped-aligner-length=</b>&lt;number&gt; Maximum number of base pairs to attempt aligning with the gapped aligner</dt> 
 
<dt><b>--min-recursive-gap-length=</b>&lt;number&gt; Minimum size of gaps that Mauve will perform recursive MUM anchoring on (Default is 200)</dt> 

</dl> <h3>Signed permutation matrix options:</h3>
<dl> 
<dt><b>--permutation-matrix-output=</b>&lt;file&gt; Write out the LCBs as a signed permutation matrix to the given file</dt> 
 
<dt><b>--permutation-matrix-min-weight=</b>&lt;number&gt; A permutation matrix will be written for every set of LCBs with weight between this value and the value of <b>--weight</b></dt> 

</dl> <h3>Alignment output options:</h3>
<dl> 
<dt><b>--alignment-output-dir=</b>&lt;directory&gt; Outputs a set of alignment files (one per LCB) to a given directory</dt> 
 
<dt><b>--alignment-output-format=</b>&lt;directory&gt; Selects the output format for <b>--alignment-output-dir</b></dt> 
 
<dt><b>--output-alignment=</b>&lt;file&gt; Write out an XMFA format alignment to the designated file</dt> 

</dl>
<p>Supported alignment output formats are: phylip, clustal, msf, nexus, mega, codon</p>
