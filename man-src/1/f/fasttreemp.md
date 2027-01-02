---
title: "fasttreeMP(1)"
name: "fasttreemp"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fasttreemp/"
description: "fasttreeMP – create phylogenetic trees from alignments of nucleotide or protein sequences (openMP version)"
---

<p>fasttreeMP – create phylogenetic trees from alignments of nucleotide or protein sequences (openMP version)</p> <h2>DESCRIPTION</h2>
<p>fasttreeMP infers approximately-maximum-likelihood phylogenetic trees from alignments of nucleotide or protein sequences. It handles alignments with up to a million of sequences in a reasonable amount of time and memory.</p>
<p>fasttreeMP is more accurate than PhyML 3 with default settings, and much more accurate than the distance-matrix methods that are traditionally used for large alignments. fasttreeMP uses the Jukes-Cantor or generalized time-reversible (GTR) models of nucleotide evolution and the JTT (Jones-Taylor-Thornton 1992) model of amino acid evolution. To account for the varying rates of evolution across sites, fasttreeMP uses a single rate for each site (the &quot;CAT&quot; approximation). To quickly estimate the reliability of each split in the tree, fasttreeMP computes local support values with the Shimodaira-Hasegawa test (these are the same as PhyML 3's &quot;SH-like local supports&quot;).</p> <h2>SYNOPSIS</h2>
<p>fasttreeMP protein_alignment &gt; tree</p><p>fasttreeMP -nt nucleotide_alignment &gt; tree</p><p>fasttreeMP -nt -gtr &lt; nucleotide_alignment &gt; tree</p><p>fasttreeMP accepts alignments in fasta or phylip interleaved formats</p><h3>Common options (must be before the alignment file):</h3><p>-quiet to suppress reporting information</p><p>-nopr to suppress progress indicator</p><p>-log logfile -- save intermediate trees, settings, and model details</p><p>-fastest -- speed up the neighbor joining phase &amp; reduce memory usage</p><dl> 
 
<dd>(recommended for &gt;50,000 sequences)</dd>
</dl><pre><code>-n &lt;number&gt; to analyze multiple alignments (phylip format only)</code></pre><dl> 
 
<dd>(use for global bootstrap, with seqboot and CompareToBootstrap.pl)</dd>
</dl><p>-nosupport to not compute support values</p><pre><code>-intree newick_file to set the starting tree(s)</code></pre><p>-intree1 newick_file to use this starting tree for all the alignments</p><dl> 
 
<dd>(for faster global bootstrap on huge alignments)</dd>
</dl><pre><code>-pseudo to use pseudocounts (recommended for highly gapped sequences)
-gtr -- generalized time-reversible model (nucleotide alignments only)
-wag -- Whelan-And-Goldman 2001 model (amino acid alignments only)</code></pre><p>-quote -- allow spaces and other restricted characters (but not ' characters) in</p><dl> 
 
<dd>sequence names and quote names in the output tree (fasta input only; fasttreeMP will not be able to read these trees back in</dd>
</dl><p>-noml to turn off maximum-likelihood</p><p>-nome to turn off minimum-evolution NNIs and SPRs</p><dl> 
 
<dd>(recommended if running additional ML NNIs with <b>-intree</b>)</dd>
</dl><p>-nome -mllen with -intree to optimize branch lengths for a fixed topology</p><pre><code>-cat # to specify the number of rate categories of sites (default 20)</code></pre><dl> 
 
<dd>or <b>-nocat</b> to use constant rates</dd>
</dl><p>-gamma -- after optimizing the tree under the CAT approximation,</p><dl> 
 
<dd>rescale the lengths to optimize the Gamma20 likelihood</dd>
</dl><p>-constraints constraintAlignment to constrain the topology search</p><dl> 
 
<dd>constraintAlignment should have 1s or 0s to indicates splits</dd>
</dl><p>-expert -- see more options</p><h3>Detailed usage for fasttreeMP 2.1.4 SSE3:</h3><p>fasttreeMP [-nt] [-n 100] [-quote] [-pseudo | -pseudo 1.0]</p><dl> 
 
<dd>[-boot 1000 | <b>-nosupport]</b> [-intree starting_trees_file | <b>-intree1</b> starting_tree_file] [-quiet | <b>-nopr]</b> [-nni 10] [-spr 2] [-noml | <b>-mllen</b> | <b>-mlnni</b> 10] [-mlacc 2] [-cat 20 | <b>-nocat]</b> [-gamma] [-slow | <b>-fastest]</b> [-2nd | <b>-no2nd]</b> [-slownni] [-seed 1253] [-top | <b>-notop]</b> [-topm 1.0 [-close 0.75] [-refresh 0.8]] [-matrix Matrix | <b>-nomatrix]</b> [-nj | <b>-bionj]</b> [-wag] [-nt] [-gtr] [-gtrrates ac ag at cg ct gt] [-gtrfreq A C G T] [ <b>-constraints</b> constraintAlignment [ <b>-constraintWeight</b> 100.0 ] ] [-log logfile]</dd> 
 
<dd>[ alignment_file ]</dd> 
 
<dd>&gt; newick_tree</dd>
</dl><p>or</p><p>fasttreeMP [-nt] [-matrix Matrix | -nomatrix] [-rawdist] -makematrix [alignment]</p><dl> 
 
<dd>[-n 100] &gt; phylip_distance_matrix</dd> 
 
<dd>fasttreeMP supports fasta or phylip interleaved alignments By default fasttreeMP expects protein alignments, use <b>-nt</b> for nucleotides fasttreeMP reads standard input if no alignment file is given</dd>
</dl><h3>Input/output options:</h3><p>-n -- read in multiple alignments in. This only</p><dl> 
 
<dd>works with phylip interleaved format. For example, you can use it with the output from phylip's seqboot. If you use <b>-n</b>, fasttreeMP will write 1 tree per line to standard output.</dd>
</dl><p>-intree newickfile -- read the starting tree in from newickfile.</p><dl> 
 
<dd>Any branch lengths in the starting trees are ignored.</dd>
</dl><p>-intree with -n will read a separate starting tree for each alignment.</p><p>-intree1 newickfile -- read the same starting tree for each alignment</p><p>-quiet -- do not write to standard error during normal operation (no progress</p><dl> 
 
<dd>indicator, no options summary, no likelihood values, etc.)</dd>
</dl><p>-nopr -- do not write the progress indicator to stderr</p><p>-log logfile -- save intermediate trees so you can extract</p><dl> 
 
<dd>the trees and restart long-running jobs if they crash <b>-log</b> also reports the per-site rates (1 means slowest category)</dd>
</dl><p>-quote -- quote sequence names in the output and allow spaces, commas,</p><dl> 
 
<dd>parentheses, and colons in them but not ' characters (fasta files only)</dd>
</dl><h3>Distances:</h3><dl> 
 
<dd>Default: For protein sequences, log-corrected distances and an</dd> 
 
<dd>amino acid dissimilarity matrix derived from BLOSUM45</dd> 
 
<dd>or for nucleotide sequences, Jukes-Cantor distances To specify a different matrix, use <b>-matrix</b> FilePrefix or <b>-nomatrix</b> Use <b>-rawdist</b> to turn the log-correction off or to use %different instead of Jukes-Cantor</dd>
</dl><p>-pseudo [weight] -- Use pseudocounts to estimate distances between</p><dl> 
 
<dd>sequences with little or no overlap. (Off by default.) Recommended if analyzing the alignment has sequences with little or no overlap. If the weight is not specified, it is 1.0</dd>
</dl><h3>Topology refinement:</h3><dl> 
 
<dd>By default, fasttreeMP tries to improve the tree with up to 4*log2(N) rounds of minimum-evolution nearest-neighbor interchanges (NNI), where N is the number of unique sequences, 2 rounds of subtree-prune-regraft (SPR) moves (also min. evo.), and up to 2*log(N) rounds of maximum-likelihood NNIs. Use <b>-nni</b> to set the number of rounds of min. evo. NNIs, and <b>-spr</b> to set the rounds of SPRs. Use <b>-noml</b> to turn off both min-evo NNIs and SPRs (useful if refining</dd> 
 
<dd>an approximately maximum-likelihood tree with further NNIs)</dd> 
 
<dd>Use <b>-sprlength</b> set the maximum length of a SPR move (default 10) Use <b>-mlnni</b> to set the number of rounds of maximum-likelihood NNIs Use <b>-mlacc</b> 2 or <b>-mlacc</b> 3 to always optimize all 5 branches at each NNI,</dd> 
 
<dd>and to optimize all 5 branches in 2 or 3 rounds</dd> 
 
<dd>Use <b>-mllen</b> to optimize branch lengths without ML NNIs Use <b>-mllen</b> <b>-nome</b> with <b>-intree</b> to optimize branch lengths on a fixed topology Use <b>-slownni</b> to turn off heuristics to avoid constant subtrees (affects both</dd> 
 
<dd>ML and ME NNIs)</dd>
</dl><h3>Maximum likelihood model options:</h3><pre><code>-wag -- Whelan-And-Goldman 2001 model instead of (default) Jones-Taylor-Thorton 1992 model (a.a. only)
-gtr -- generalized time-reversible instead of (default) Jukes-Cantor (nt only)
-cat # -- specify the number of rate categories of sites (default 20)
-nocat -- no CAT model (just 1 category)</code></pre><p>-gamma -- after the final round of optimizing branch lengths with the CAT model,</p><dl> 
 
<dd>report the likelihood under the discrete gamma model with the same number of categories. fasttreeMP uses the same branch lengths but optimizes the gamma shape parameter and the scale of the lengths. The final tree will have rescaled lengths. Used with <b>-log</b>, this also generates per-site likelihoods for use with CONSEL, see GammaLogToPaup.pl and documentation on the fasttreeMP web site.</dd>
</dl><h3>Support value options:</h3><dl> 
 
<dd>By default, fasttreeMP computes local support values by resampling the site likelihoods 1,000 times and the Shimodaira Hasegawa test. If you specify <b>-nome</b>, it will compute minimum-evolution bootstrap supports instead In either case, the support values are proportions ranging from 0 to 1</dd> 
 
<dd>Use <b>-nosupport</b> to turn off support values or <b>-boot</b> 100 to use just 100 resamples Use <b>-seed</b> to initialize the random number generator</dd>
</dl><h3>Searching for the best join:</h3><dl> 
 
<dd>By default, fasttreeMP combines the 'visible set' of fast neighbor-joining with</dd> 
 
<dd>local hill-climbing as in relaxed neighbor-joining</dd>
</dl><pre><code>-slow -- exhaustive search (like NJ or BIONJ, but different gap handling)</code></pre><p>-slow takes half an hour instead of 8 seconds for 1,250 proteins</p><p>-fastest -- search the visible set (the top hit for each node) only</p><dl> 
 
<dd>Unlike the original fast neighbor-joining, <b>-fastest</b> updates visible(C) after joining A and B if join(AB,C) is better than join(C,visible(C)) <b>-fastest</b> also updates out-distances in a very lazy way, <b>-fastest</b> sets <b>-2nd</b> on as well, use <b>-fastest</b> <b>-no2nd</b> to avoid this</dd>
</dl><h3>Top-hit heuristics:</h3><dl> 
 
<dd>By default, fasttreeMP uses a top-hit list to speed up search Use <b>-notop</b> (or <b>-slow</b>) to turn this feature off</dd> 
 
<dd>and compare all leaves to each other, and all new joined nodes to each other</dd>
</dl><pre><code>-topm 1.0 -- set the top-hit list size to parameter*sqrt(N)</code></pre><dl> 
 
<dd>fasttreeMP estimates the top m hits of a leaf from the top 2*m hits of a 'close' neighbor, where close is defined as d(seed,close) &lt; 0.75 * d(seed, hit of rank 2*m), and updates the top-hits as joins proceed</dd>
</dl><p>-close 0.75 -- modify the close heuristic, lower is more conservative</p><p>-refresh 0.8 -- compare a joined node to all other nodes if its</p><dl> 
 
<dd>top-hit list is less than 80% of the desired length, or if the age of the top-hit list is log2(m) or greater</dd>
</dl><p>-2nd or -no2nd to turn 2nd-level top hits heuristic on or off</p><dl> 
 
<dd>This reduces memory usage and running time but may lead to marginal reductions in tree quality. (By default, <b>-fastest</b> turns on <b>-2nd</b>.)</dd>
</dl><h3>Join options:</h3><pre><code>-nj: regular (unweighted) neighbor-joining (default)</code></pre><p>-bionj: weighted joins as in BIONJ</p><dl> 
 
<dd>fasttreeMP will also weight joins during NNIs</dd>
</dl><h3>Constrained topology search options:</h3><p>-constraints alignmentfile -- an alignment with values of 0, 1, and -</p><dl> 
 
<dd>Not all sequences need be present. A column of 0s and 1s defines a constrained split. Some constraints may be violated (see 'violating constraints:' in standard error).</dd>
</dl><p>-constraintWeight -- how strongly to weight the constraints. A value of 1</p><dl> 
 
<dd>means a penalty of 1 in tree length for violating a constraint Default: 100.0</dd>
</dl><p>For more information, see http://www.microbesonline.org/fasttree/</p><dl> 
 
<dd>or the comments in the source code</dd> 
 
<dd>fasttreeMP protein_alignment &gt; tree fasttreeMP <b>-nt</b> nucleotide_alignment &gt; tree fasttreeMP <b>-nt</b> <b>-gtr</b> &lt; nucleotide_alignment &gt; tree</dd>
</dl><p>fasttreeMP accepts alignments in fasta or phylip interleaved formats</p><h3>Common options (must be before the alignment file):</h3><p>-quiet to suppress reporting information</p><p>-nopr to suppress progress indicator</p><p>-log logfile -- save intermediate trees, settings, and model details</p><p>-fastest -- speed up the neighbor joining phase &amp; reduce memory usage</p><dl> 
 
<dd>(recommended for &gt;50,000 sequences)</dd>
</dl><pre><code>-n &lt;number&gt; to analyze multiple alignments (phylip format only)</code></pre><dl> 
 
<dd>(use for global bootstrap, with seqboot and CompareToBootstrap.pl)</dd>
</dl><p>-nosupport to not compute support values</p><pre><code>-intree newick_file to set the starting tree(s)</code></pre><p>-intree1 newick_file to use this starting tree for all the alignments</p><dl> 
 
<dd>(for faster global bootstrap on huge alignments)</dd>
</dl><pre><code>-pseudo to use pseudocounts (recommended for highly gapped sequences)
-gtr -- generalized time-reversible model (nucleotide alignments only)
-wag -- Whelan-And-Goldman 2001 model (amino acid alignments only)</code></pre><p>-quote -- allow spaces and other restricted characters (but not ' characters) in</p><dl> 
 
<dd>sequence names and quote names in the output tree (fasta input only; fasttreeMP will not be able to read these trees back in</dd>
</dl><p>-noml to turn off maximum-likelihood</p><p>-nome to turn off minimum-evolution NNIs and SPRs</p><dl> 
 
<dd>(recommended if running additional ML NNIs with <b>-intree</b>)</dd>
</dl><p>-nome -mllen with -intree to optimize branch lengths for a fixed topology</p><pre><code>-cat # to specify the number of rate categories of sites (default 20)</code></pre><dl> 
 
<dd>or <b>-nocat</b> to use constant rates</dd>
</dl><p>-gamma -- after optimizing the tree under the CAT approximation,</p><dl> 
 
<dd>rescale the lengths to optimize the Gamma20 likelihood</dd>
</dl><p>-constraints constraintAlignment to constrain the topology search</p><dl> 
 
<dd>constraintAlignment should have 1s or 0s to indicates splits</dd>
</dl><p>-expert -- see more options</p><p>For more information, see http://www.microbesonline.org/fasttree/</p>
