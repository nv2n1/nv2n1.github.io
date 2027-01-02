---
title: "progressiveMauve(1)"
name: "progressivemauve"
section: "1"
letter: "p"
url: "/docs/linux/man/1-progressivemauve/"
description: "progressiveMauve – efficiently constructing multiple genome alignments"
---

<p>progressiveMauve – efficiently constructing multiple genome alignments</p> <h2>DESCRIPTION</h2>
<p>progressiveMauve usage:</p>
<p>When each genome resides in a separate file: progressiveMauve [options] &lt;seq1 filename&gt; ... &lt;seqN filename&gt;</p>
<p>When all genomes are in a single file: progressiveMauve [options] &lt;seq filename&gt;</p> <h2>OPTIONS</h2>
<p><b>--island-gap-size=</b>&lt;number&gt; Alignment gaps above this size in nucleotides are considered to be islands [20]</p>
<p><b>--profile=</b>&lt;file&gt; (Not yet implemented) Read an existing sequence alignment in XMFA format and align it to other sequences or alignments</p>
<p><b>--apply-backbone=</b>&lt;file&gt; Read an existing sequence alignment in XMFA format and apply backbone statistics to it</p>
<p><b>--disable-backbone</b> Disable backbone detection</p>
<p><b>--mums</b> Find MUMs only, do not attempt to determine locally collinear blocks (LCBs)</p>
<p><b>--seed-weight=</b>&lt;number&gt; Use the specified seed weight for calculating initial anchors</p>
<dl> 
<dt><b>--output=</b>&lt;file&gt; Output file name.</dt> 
<dd>Prints to screen by default</dd>
</dl>
<p><b>--backbone-output=</b>&lt;file&gt; Backbone output file name (optional).</p>
<p><b>--match-input=</b>&lt;file&gt; Use specified match file instead of searching for matches</p>
<p><b>--input-id-matrix=</b>&lt;file&gt; An identity matrix describing similarity among all pairs of input sequences/alignments</p>
<p><b>--max-gapped-aligner-length=</b>&lt;number&gt; Maximum number of base pairs to attempt aligning with the gapped aligner</p>
<p><b>--input-guide-tree=</b>&lt;file&gt; A phylogenetic guide tree in NEWICK format that describes the order in which sequences will be aligned</p>
<p><b>--output-guide-tree=</b>&lt;file&gt; Write out the guide tree used for alignment to a file</p>
<p><b>--version</b> Display software version information</p>
<p><b>--debug</b> Run in debug mode (perform internal consistency checks--very slow)</p>
<dl> 
<dt><b>--scratch-path-1=</b>&lt;path&gt; Designate a path that can be used for temporary data storage.</dt> 
<dd>Two or more paths should be specified.</dd> 
<dt><b>--scratch-path-2=</b>&lt;path&gt; Designate a path that can be used for temporary data storage.</dt> 
<dd>Two or more paths should be specified.</dd>
</dl>
<p><b>--collinear</b> Assume that input sequences are collinear--they have no rearrangements</p>
<dl> 
<dt><b>--scoring-scheme=</b>&lt;ancestral|sp_ancestral|sp&gt; Selects the anchoring score function.</dt> 
<dd>Default is extant sum-of-pairs (sp).</dd>
</dl>
<p><b>--no-weight-scaling</b> Don't scale LCB weights by conservation distance and breakpoint distance</p>
<dl> 
<dt><b>--max-breakpoint-distance-scale=</b>&lt;number [0,1]&gt; Set the maximum weight scaling by breakpoint distance.</dt> 
<dd>Defaults to 0.5</dd> 
<dt><b>--conservation-distance-scale=</b>&lt;number [0,1]&gt; Scale conservation distances by this amount.</dt> 
<dd>Defaults to 0.5</dd> 
<dt><b>--muscle-args=</b>&lt;arguments in quotes&gt; Additional command-line options for MUSCLE.</dt> 
<dd>Any quotes should be escaped with a backslash</dd>
</dl>
<p><b>--skip-refinement</b> Do not perform iterative refinement</p>
<p><b>--skip-gapped-alignment</b> Do not perform gapped alignment</p>
<p><b>--bp-dist-estimate-min-score=</b>&lt;number&gt; Minimum LCB score for estimating pairwise breakpoint distance</p>
<p><b>--mem-clean</b> Set this to true when debugging memory allocations</p>
<p><b>--gap-open=</b>&lt;number&gt; Gap open penalty</p>
<dl> 
<dt><b>--repeat-penalty=</b>&lt;negative|zero&gt; Sets whether the repeat scores go negative or go to zero for highly repetitive sequences.</dt> 
<dd>Default is negative.</dd>
</dl>
<p><b>--gap-extend=</b>&lt;number&gt; Gap extend penalty</p>
<p><b>--substitution-matrix=</b>&lt;file&gt; Nucleotide substitution matrix in NCBI format</p>
<p><b>--weight=</b>&lt;number&gt; Minimum pairwise LCB score</p>
<p><b>--min-scaled-penalty=</b>&lt;number&gt; Minimum breakpoint penalty after scaling the penalty by expected divergence</p>
<p><b>--hmm-p-go-homologous=</b>&lt;number&gt; Probability of transitioning from the unrelated to the homologous state [0.00001]</p>
<p><b>--hmm-p-go-unrelated=</b>&lt;number&gt; Probability of transitioning from the homologous to the unrelated state [0.000000001]</p>
<p><b>--hmm-identity=</b>&lt;number&gt; Expected level of sequence identity among pairs of sequences, ranging between 0 and 1 [0.7]</p>
<p><b>--seed-family</b> Use a family of spaced seeds to improve sensitivity</p>
<p><b>--solid-seeds</b> Use solid seeds. Do not permit substitutions in anchor matches.</p>
<p><b>--coding-seeds</b> Use coding pattern seeds. Useful to generate matches coding regions with 3rd codon position degeneracy.</p>
<p><b>--disable-cache</b> Disable recursive anchor search cacheing to workaround a crash bug</p>
<p><b>--no-recursion</b> Disable recursive anchor search</p> <h2>EXAMPLES</h2>
<p>progressiveMauve --output=my_seqs.xmfa my_genome1.gbk my_genome2.gbk my_genome3.fasta</p>
<p>If genomes are in a single file and have no rearrangement: progressiveMauve --collinear --output=my_seqs.xmfa my_genomes.fasta</p>
