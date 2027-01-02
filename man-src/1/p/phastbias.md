---
title: "phastBias(1)"
name: "phastbias"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phastbias/"
description: "phastBias – Identify regions of the alignment which are affected by gBGC,"
---

<p>phastBias – Identify regions of the alignment which are affected by gBGC,</p> <h2>SYNOPSIS</h2>
<p>The alignment file can be in any of several file formats (see --msa-format). The neutral model must be in the .mod format produced by the phyloFit program. The foreground_branch should identify a branch of the tree (internal branches can be named with tree_doctor --name-ancestors).</p><h2>DESCRIPTION</h2>
<p>Identify regions of the alignment which are affected by gBGC, indicated by a cluster of weak-to-strong (A/T -&gt; G/C) substitutions amidst a deficit of strong-to-weak substitutions on a particular branch of the tree. The regions are identified by a phylo-HMM with four states: neutral, conserved, neutral with gBGC, and conserved with gBGC.</p> <h3>OUTPUT:</h3>
<p>phastBias produces a wig file with scores for every position in the alignment indicating the probability of being in one of the gBGC states. It can also produce gBGC tracts by thresholding this probability at 0.5, or a matrix of probabilities for all four states. See OUTPUT OPTIONS below.</p> <h2>OPTIONS</h2> <h3>GENERAL OPTIONS:</h3>
<p><b>--help</b>,-h Print this help message.</p>
<p>TUNING PARAMETER OPTIONS:</p>
<dl> 
 
<dd>gBGC PARAMETERS:</dd>
</dl>
<p><b>--bgc</b> &lt;B&gt;</p>
<dl> 
<dt>The B parameter describes the strength of gBGC.</dt> 
<dd>It must be &gt; 0.</dd>
<dd>Too low of a value may yield false positives, as the gBGC model becomes indistinguishable from the non-gBGC model.</dd> 
 
<dd>Default: 3</dd></dl>
<p><b>--estimate-bgc</b> &lt;0|1&gt; Use &quot;--estimate-bgc 1&quot; to estimate B by maximum likelihood. Default: 0</p>
<p><b>--bgc-exp-length</b> &lt;length&gt;</p>
<dl> 
<dt>Set the prior expected length of gBGC tracts.</dt> 
<dd>This is equivalent to</dd>
<dd>1/alpha in the parametrization defined by Capra et al, where alpha is the rate out of gBGC states.</dd> 
 
<dd>Default: 1000</dd></dl>
<p><b>--estimate-bgc-exp-length</b> &lt;0|1&gt; Use &quot;--estimate-bgc-exp-length 1&quot; to estimate this parameter by an</p>
<dl> 
 
<dd>expectation-maximization algorithm.</dd> 
 
<dd>Default: 0</dd>
</dl>
<p><b>--bgc-target-coverage</b> &lt;coverage&gt;</p>
<dl> 
 
<dd>Set the prior for gBGC tract coverage (as a fraction between 0 and 1).</dd> 
 
<dd>This is represented in the model as beta/(alpha+beta), where beta is the rate into the gBGC state, and alpha is the rate out of the gBGC state.</dd> 
 
<dd>Default: 0.01</dd>
</dl>
<p><b>--estimate-bgc-target-coverage</b> &lt;0|1&gt; Use &quot;--estimate-bgc-target-coverage 0&quot; to hold this parameter constant. Default: 1 (This is the only parameter estimated by default.)</p> <h3>CONSERVATION PARAMETERS:</h3>
<p>Note: it is not recommended to tune these parameters with phastBias.</p>
<p>Rather, phastCons may be used to determine the best values for rho and the transition rates into/out of conserved elements. See phastCons <b>--help</b> and the phastCons HOWTO (available online) to learn about tuning these parameters.</p>
<p><b>--rho</b> &lt;rho&gt;</p>
<dl> 
<dt>Set the scaling factor for branch lengths in conserved states.</dt> 
<dd>Rho should</dd>
<dd>be between 0 and 1.</dd> 
 
<dd>Default: 0.31</dd></dl>
<p><b>--cons-exp-length</b> &lt;length&gt;</p>
<dl> 
<dt>Set the prior expected length of conserved elements.</dt> 
<dd>This parameter is</dd>
<dd>held constant; if you want to tune it, it is recommended to do this with the phastCons program under a non-gBGC model (see the <b>--expected-length</b> option in phastCons). Default: 45</dd></dl>
<p><b>--cons-target-coverage</b> &lt;cov&gt;</p>
<dl> 
 
<dd>Set the prior for coverage of conserved elements (as a fraction between 0 and 1). Like the <b>--cons-exp-length</b> above, this parameter is also held constant, but can be tuned with phastCons (see phastCons <b>--transitions</b>). Default: 0.3</dd>
</dl> <h3>OTHER PARAMETERS:</h3>
<p><b>--scale</b> &lt;scale&gt; Set an overall scaling factor for the branch lengths in all states. Default: 1</p>
<p><b>--estimate-scale</b> &lt;0|1&gt;</p>
<dl> 
 
<dd>Rescale the branches in all states by a scaling factor determined by</dd> 
 
<dd>maximum likelihood (initialized by <b>--scale</b> above). Default: 0</dd>
</dl>
<p><b>--eqfreqs-from-msa</b> &lt;0|1&gt;</p>
<dl> 
 
<dd>Reset equilibrium frequencies of A,C,G,T based on frequencies observed in the alignment. Otherwise will not be altered from input model. Default: 1</dd>
</dl> <h3>OUTPUT OPTIONS</h3>
<p><b>--output-tracts</b> &lt;file.gff&gt;</p>
<dl> 
 
<dd>Print a GFF file identifying all regions with posterior probability of being in a gBGC state &gt; 0.5.</dd>
</dl>
<p><b>--posteriors</b> &lt;none|wig|full&gt;</p>
<dl> 
 
<dd>Use this option to control posterior probability output, which is written to stdout. &quot;none&quot; implies do not output anything; wig outputs a standard fixed-step wiggle file giving the probability that each base is assigned to a gBGC state; &quot;full&quot; outputs a table with five columns. The first column is the coordinate (1-based relative to the first sequence in the alignment), followed by the probabilities of each of the four states: neutral, conserved, gBGC neutral, gBGC conserved.</dd> 
 
<dd>Default: wig</dd>
</dl>
<p><b>--output-mods</b> &lt;output_root&gt;</p>
<dl> 
 
<dd>Print out the tree models for all four states to &lt;output_root&gt;.cons.mod, &lt;output_root&gt;.neutral.mod, &lt;output_root&gt;.gBGC_cons.mod, and &lt;output_root&gt;.gBGC_neutral.mod.</dd>
</dl>
<p><b>--informative-fn</b>,-i &lt;file.gff&gt;</p>
<dl> 
 
<dd>Print a GFF containing regions of the alignment which are informative for gBGC. Note: only works properly if foreground branch is a single branch (not a group of branches).</dd>
</dl>
<p><b>--informative-only</b>,-o</p>
<dl> 
 
<dd>(To be used with <b>--informative-fn</b>). Print the informative regions, then quit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Capra JA, Hubisz MJ, Kostka D, Pollard KS, Siepel A: A Model-Based Analysis of GC-Biased Gene Conversion in the Human and Chimpanzee Genomes. (Manuscript in submission).</p>
