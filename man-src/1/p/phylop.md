---
title: "phyloP(1)"
name: "phylop"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phylop/"
description: "phyloP – Compute conservation or acceleration p-values based on an alignment and The phylogenetic model must be in the .mod format produced by the phyloFit program. The alignment file can be in any of several file..."
---

<p>phyloP – Compute conservation or acceleration p-values based on an alignment and The phylogenetic model must be in the .mod format produced by the phyloFit program. The alignment file can be in any of several file formats (see <b>--msa-format</b>). No alignment is required with the <b>--null</b> option.</p> <h2>DESCRIPTION</h2>
<p>Compute conservation or acceleration p-values based on an alignment and a model of neutral evolution. Will also compute p-values of conservation/acceleration in a subtree and in its complementary supertree given the whole tree (see <b>--subtree</b>). P-values can be produced for entire input alignments (the default), pre-specified intervals within an alignment (see <b>--features</b>), or individual sites (see <b>--wig-scores</b> and <b>--base-by-base</b>).</p>
<p>The default behavior is to compute a null distribution for the total number of substitutions from the tree model, an estimate of the number of substitutions that have actually occurred, and the p-value of this estimate wrt the null distribution. These computations are performed as described by Siepel, Pollard, and Haussler (2006). In addition to the SPH method, phyloP can compute p-values or conservation/acceleration scores using a likelihood ratio test (<b>--method</b> LRT), a score-based test (<b>--method</b> SCORE), or a procedure similar to that used by GERP (Cooper et al., 2005) (<b>--method</b> GERP). These alternative methods are currently supported only with <b>--base-by-base</b>, <b>--wig-scores</b>, or <b>--features</b>.</p>
<p>The main advantage of the SPH method is that it can provide a complete and exact description of distributions over numbers of substitutions. However, simulation experiments suggest that the LRT and SCORE methods have somewhat better power than SPH for identifying selection, especially when the expected number of substitutions is small (e.g., with short branch lengths and/or short intervals/individual sites). These two methods are also faster. They are generally similar to one another in power, but in many cases SCORE is considerably faster than LRT. On the other hand, SCORE appears to have slightly less power than LRT at low false positive rates, i.e., for cases of extreme selection. Thus, when using <b>--base-by-base</b>, <b>--wig-scores</b>, or <b>--features</b>, LRT is recommended for most purposes, but SCORE is a good alternative if speed is an issue. When computing p-values with the SPH method, the default is to use the posterior expected number of substitutions as an estimate of the actual number. This is a conservative estimate, because it is biased toward the mean of the null distribution by the prior. These p-values can be made less conservative with <b>--fit-model</b> and more conservative with <b>--confidence-interval</b> (see below).</p> <h2>EXAMPLE</h2>
<p>1. Using the SPH method, compute and report p-values of conservation and acceleration for a given alignment with respect to a neutral model of evolution. Estimated numbers of substitutions are also reported.</p>
<dl> 
 
<dd>phyloP neutral.mod alignment.fa &gt; report.txt</dd>
</dl>
<p>The file neutral.mod could be produced by running phyloFit on data from ancestral repeats or fourfold degenerate sites with an appropriate tree topology and substitution model.</p>
<p>2. Compute and report p-values of conservation and acceleration for a particular subtree of interest (using SPH).</p>
<dl> 
 
<dd>phyloP <b>--subtree</b> human-mouse_lemur neutral.mod alignment.fa &gt; report.txt</dd>
</dl>
<p>Here human-mouse_lemur denote the most recent common ancestor of human and mouse_lemur, which is the node that defines the primate clade in this phylogeny. The tree_doctor program with the <b>--name-ancestors</b> option can be used to assign names to ancestral nodes of the tree.</p>
<p>3. Describe the complete null distribution over the number of substitutions for a 10bp alignment given the specified neutral model (using SPH).</p>
<dl> 
 
<dd>phyloP <b>--null</b> 10 neutral.mod &gt; null.txt</dd>
</dl>
<p>A two-column table is produced with numbers of substitutions and their probabilities, up to an appropriate upper limit.</p>
<p>4. Describe the complete posterior distribution over the number of substitutions in a given alignment (using SPH).</p>
<dl> 
 
<dd>phyloP <b>--posterior</b> neutral.mod alignment.fa &gt; posterior.txt</dd>
</dl>
<p>5. Compute conservation scores (<b>-log10</b> p-values) for each site in an alignment and output them in the fixed-step wig format (see http://genome.ucsc.edu/goldenPath/help/wiggle.html). Use the likelihood ratio test (LRT) method.</p>
<dl> 
 
<dd>phyloP <b>--wig-scores</b> <b>--method</b> LRT neutral.mod alignment.fa &gt; scores.wig</dd>
</dl>
<p>The <b>--mode</b> option can be used instead to produce acceleration scores (ACC), scores of nonneutrality (NNEUT), or scores that summarize conservation and acceleration (CONACC). The <b>--base-by-base</b> option can be used to output additional statistics of interest (estimated scale factors, log10 likelihood ratios, etc.). As discussed above, several arguments to <b>--method</b> are possible.</p>
<p>6. Similarly, compute scores describing lineage-specific conservation in primates.</p>
<dl> 
 
<dd>phyloP <b>--wig-scores</b> <b>--method</b> LRT <b>--subtree</b> human-mouse_lemur neutral.mod alignment.fa &gt; scores.wig</dd>
</dl>
<p>7. Compute conservation p-values and associated statistics for each element in a BED file. This time use a score test and allow for acceleration as well as conservation, flagging elements under acceleration by making their p-values negative (CONACC mode).</p>
<dl> 
 
<dd>phyloP <b>--features</b> elements.bed <b>--method</b> SCORE <b>--mode</b> CONACC neutral.mod alignment.fa &gt; element-scores.txt</dd>
</dl>
<p>This option can also be used with <b>--subtree</b>. The <b>--gff-scores</b> option can be used to output the original features in GFF format with scores equal to <b>-log10</b> p. Note that the input file can be in GFF instead of BED format.</p> <h2>OPTIONS</h2>
<p><b>--msa-format</b>, <b>-i</b> FASTA|PHYLIP|MPM|MAF|SS</p>
<dl> 
 
<dd>Alignment format (default is to guess format from file contents).</dd>
</dl>
<p><b>--method</b>, <b>-m</b> SPH|LRT|SCORE|GERP</p>
<dl> 
 
<dd>Method used to compute p-values or conservation/acceleration scores (Default SPH). The likelihood ratio test (LRT) and score test (SCORE) compare an alternative model having a free scale parameter with the given neutral model, or, if <b>--subtree</b> is used, an alternative model having free scale parameters for the supertree and subtree with a null model having a single free scale parameter. P-values are computed by comparing test statistics with asymptotic chi-square null distributions. The GERP-like method (GERP) estimates the number of &quot;rejected substitutions&quot; per base by comparing the (per-site) maximum likelihood expected number of substitutions with the expected number under the neutral model. Currently LRT, SCORE, and GERP can be used only with <b>--base-by-base</b>, <b>--wig-scores</b>, or <b>--features</b>.</dd>
</dl>
<p><b>--wig-scores</b>, <b>-w</b></p>
<dl> 
 
<dd>Compute separate p-values per site, and then compute site-specific conservation (acceleration) scores as <b>-log10</b>(p). Output base-by-base scores in fixed-step wig format, using the coordinate system of the reference sequence (see <b>--refidx</b>). In GERP mode, outputs rejected substitutions per site instead of <b>-log10</b> p-values.</dd>
</dl>
<p><b>--base-by-base</b>, <b>-b</b></p>
<dl> 
 
<dd>Like <b>--wig-scores</b>, but outputs multiple values per site, in a method-dependent way. With 'SPH', output includes mean and variance of posterior distribution, with LRT and SCORE it includes the estimated scale factor(s) and test statistics, and with GERP it includes the estimated numbers of neutral, observed, and rejected substitutions, along with the number of species available at each site.</dd>
</dl>
<p><b>--refidx</b>, <b>-r</b> &lt;refseq_idx&gt;</p>
<dl> 
 
<dd>(for use with <b>--wig-scores</b> or <b>--base-by-base</b>) Use coordinate frame of specified sequence in output. Default value is 1, first sequence in alignment; 0 indicates coordinate frame of entire multiple alignment.</dd>
</dl>
<p><b>--mode</b>, <b>-o</b> CON|ACC|NNEUT|CONACC</p>
<dl> 
 
<dd>(For use with <b>--wig-scores</b>, <b>--base-by-base</b>, or <b>--features</b>) Whether to compute one-sided p-values so that small p (large <b>-log10</b> p) indicates unexpected conservation (CON; the default) or acceleration (ACC); or two-sided p-values such that small p indicates an unexpected departure from neutrality (NNEUT). The fourth option (CONACC) uses positive values (p-values or scores) to indicate conservation and negative values to indicate acceleration. In GERP mode, CON and CONACC both report the number of rejected substitutions R (which may be negative), while ACC reports <b>-R</b>, and NNEUT reports abs(R).</dd>
</dl>
<p><b>--features</b>, <b>-f</b> &lt;file&gt;</p>
<dl> 
 
<dd>Read features from &lt;file&gt; (GFF or BED format) and output a table of p-values and related statistics with one row per feature. The features are assumed to use the coordinate frame of the first sequence in the alignment. Not for use with <b>--null</b> or <b>--posterior</b>. See also <b>--gff-scores</b>.</dd>
</dl>
<p><b>--gff-scores</b>, <b>-g</b></p>
<dl> 
 
<dd>(For use with features) Instead of a table, output a GFF and assign each feature a score equal to its <b>-log10</b> p-value.</dd>
</dl>
<p><b>--subtree</b>, <b>-s</b> &lt;node-name&gt;</p>
<dl> 
 
<dd>(Not available in GERP mode) Partition the tree into the subtree beneath the node whose name is given and the complementary supertree, and consider conservation/acceleration in the subtree given the supertree. The branch above the specified node is included with the subtree. Thus, given the tree &quot;((human,chimp)primate,(mouse,rat)rodent)&quot;, the option &quot;--subtree primate&quot; will create one partition consisting of human, chimp, and the branch leading to them, and another partition consisting of the rest of the tree; &quot;--subtree human&quot; will create one partition consisting only of human and the branch leading to it and another partition consisting of the rest of the tree. In 'SPH' mode, a reversible substitution model is assumed.</dd>
</dl>
<p><b>--branch</b>, <b>-B</b> &lt;node-name(s)&gt;</p>
<dl> 
 
<dd>(Not available in GERP or SPH mode). Like subtree, but partitions the tree into the set of named branches (each named by its child node), and all the remaining branches. Then tests for conservation/ acceleration in the set of named branches relative to the others. The argument is a comma-delimited list of child nodes.</dd>
</dl>
<p><b>--chrom</b>, <b>-N</b> &lt;name&gt;</p>
<dl> 
 
<dd>(Optionally use with <b>--wig-scores</b> or <b>--base-by-base</b>) Chromosome name for wig output. Default is root of multiple alignment filename.</dd>
</dl>
<p><b>--log</b>, <b>-l</b> &lt;fname&gt;</p>
<dl> 
 
<dd>Write log to &lt;fname&gt; describing details of parameter optimization. Useful for debugging. (Warning: may produce large file.)</dd>
</dl>
<p><b>--seed</b>, <b>-d</b> &lt;seed&gt;</p>
<dl> 
 
<dd>Provide a random number seed, should be an integer &gt;=1. Random numbers are used in some cases to generate starting values for optimization. If not specified will use a seed based on the current time.</dd>
</dl>
<p><b>--no-prune</b>,-P</p>
<dl> 
 
<dd>Do not prune species from tree which are not in alignment. Rather, treat these species as having missing data in the alignment. Missing data does have an effect on the results when <b>--method</b> SPH is used.</dd>
</dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Produce this help message.</dd>
</dl> <h3>Options for SPH mode only</h3>
<p><b>--null</b>, <b>-n</b> &lt;nsites&gt; Compute just the null (prior) distribution of the number of substitutions, as defined by the tree model and the given number of sites, and output as a table. The 'alignment' argument will be ignored. If used with <b>--subtree</b>, the joint distribution over the number of substitutions in the specified supertree and subtree will be output instead.</p>
<p><b>--posterior</b>, <b>-p</b> Compute just the posterior distribution of the number of substitutions, given the alignment and the model, and output as a table. If used with <b>--subtree</b>, the joint distribution over the number of substitutions in the specified supertree and subtree will be output instead.</p>
<p><b>--fit-model</b>, <b>-F</b></p>
<dl> 
 
<dd>Fit model to data before computing posterior distribution, by estimating a scale factor for the whole tree or (if <b>--subtree</b>) separate scale factors for the specified subtree and supertree. Makes p-values less conservative. This option has no effect with <b>--null</b> and currently cannot be used with <b>--features</b>. It can be used with <b>--wig-scores</b> and <b>--base-by-base</b>.</dd>
</dl>
<p><b>--epsilon</b>, <b>-e</b> &lt;val&gt;</p>
<dl> 
 
<dd>(Default 1e-10 or 1e-6 if <b>--wig-scores</b> or <b>--base-by-base</b>) Threshold used in truncating tails of distributions; tail probabilities less than this value are discarded. To get accurate p-values smaller than 1e-10, this option will need to be used, at some cost in speed. Note that truncation affects only *right* tails, not left tails, so it should be an issue only with p-values of acceleration.</dd>
</dl>
<p><b>--confidence-interval</b>, <b>-c</b> &lt;val&gt;</p>
<dl> 
 
<dd>Allow for uncertainty in the estimate of the actual number of substitutions by using a (central) confidence interval about the mean of the specified size (0 &lt; val &lt; 1). To be conservative, the maximum of this interval is used when computing a p-value of conservation, and the minimum is used when computing a p-value of acceleration. The variance of the posterior is computed exactly, but the confidence interval is based on the assumption that the combined distribution will be approximately normal (true for large numbers of sites by central limit theorem).</dd>
</dl>
<p><b>--quantiles</b>, <b>-q</b></p>
<dl> 
 
<dd>(For use with <b>--null</b> or <b>--posterior</b>) Report quantiles of distribution rather than whole distribution.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cooper GM, Stone EA, Asimenos G, NISC Comparative Sequencing Program, Green ED, Batzoglou S, Sidow A. Distribution and intensity of constraint in mammalian genomic sequence. Genome Res. 2005 15(7):901-13.</p>
<p>Siepel A, Pollard KS, and Haussler D. New methods for detecting lineage-specific selection. In Proceedings of the 10th International Conference on Research in Computational Molecular Biology (RECOMB 2006), pp. 190-205.</p>
