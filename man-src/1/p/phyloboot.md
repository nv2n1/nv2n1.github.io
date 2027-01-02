---
title: "phyloBoot(1)"
name: "phyloboot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phyloboot/"
description: "phyloBoot – Generate simulated alignment data by parametric or nonparametric"
---

<p>phyloBoot – Generate simulated alignment data by parametric or nonparametric</p> <h2>DESCRIPTION</h2>
<p>Generate simulated alignment data by parametric or nonparametric bootstrapping, and/or estimate errors in phylogenetic model parameters. When estimating errors in parameters, the tree topology is not inferred <b>--</b> estimated errors are conditional on the given topology.</p>
<p>If a model is given in the form of a .mod file (&lt;model_fname&gt;), then parametric bootstrapping is performed <b>--</b> i.e., synthetic data sets are drawn from the distribution defined by the model. Otherwise, the input file is assumed to be a multiple alignment, and non-parametric bootstrapping is performed <b>--</b> i.e., sites are drawn (with replacement) from the empirical distribution defined by the given alignment.</p>
<p>The default behavior is to produce simulated alignments, estimate model parameters for each one, and then write a table to stdout with a row for each parameter and columns for the mean, standard deviation (approximate standard error), median, minimum, and maximum of estimated values, plus the boundaries of 95%% and 90%% confidence intervals.</p>
<p>The <b>--alignments-only</b> option, however, allows the parameter estimation step to be bypassed entirely, and the program to be used simply to generate simulated data sets. See usage for phyloFit for additional details on tree-building options.</p> <h2>EXAMPLE</h2>
<p>(See below for more details on options)</p>
<p>1. Estimation of parameter errors by parametric bootstrapping.</p>
<dl> 
 
<dd>phyloBoot <b>--nreps</b> 500 <b>--nsites</b> 10000 mymodel.mod &gt; par_errors</dd>
</dl>
<p>2. Estimation of parameter errors by nonparametric bootstrapping.</p>
<dl> 
 
<dd>phyloBoot <b>--nreps</b> 500 <b>--nsites</b> 10000 <b>--tree</b> &quot;((human,chimp),(mouse,rat))&quot; myalignment.fa &gt; nonpar_errors</dd>
</dl>
<p>3. Parametric generation of simulated data.</p>
<dl> 
 
<dd>phyloBoot mymodel.mod <b>--alignments-only</b> pardata <b>--nreps</b> 500 <b>--nsites</b> 10000</dd>
</dl>
<p>4. Nonparametric generation of simulated data.</p>
<dl> 
 
<dd>phyloBoot myalignment.fa <b>--alignments-only</b> nonpardata <b>--nreps</b> 500 <b>--nsites</b> 10000</dd>
</dl> <h2>OPTIONS</h2> <h3>bootstrapping options</h3>
<p><b>--nsites</b>, <b>-L</b> &lt;number&gt; Number of sites in sampled alignments. If an alignment is</p>
<dl> 
 
<dd>given (non-parametric case), default is number of sites in alignment, otherwise default is 1000.</dd>
</dl>
<p><b>--nreps</b>, <b>-n</b> &lt;number&gt; Number of replicates. Default is 100.</p>
<p><b>--msa-format</b>, <b>-i</b> FASTA|PHYLIP|MPM|MAF|SS</p>
<dl> 
<dt>(non-parametric case only)</dt> 
<dd>Alignment format. Default is to guess format from file contents.</dd>
</dl>
<p><b>--alignments-only</b>, <b>-a</b> &lt;fname_root&gt; Generate alignments and write them to files with given filename root, but do not estimate parameters.</p>
<p><b>--dump-mods</b>, <b>-d</b> &lt;fname_root&gt;</p>
<dl> 
 
<dd>Dump .mod files for individual estimated models (one for each replicate).</dd>
</dl>
<p><b>--dump-samples</b>, <b>-m</b> &lt;fname_root&gt;</p>
<dl> 
 
<dd>Dump simulated alignments to files with given filename root. Similar to <b>--alignments-only</b> but does not disable parameter estimation.</dd>
</dl>
<p><b>--dump-format</b>, <b>-o</b> FASTA|PHYLIP|MPM|SS.</p>
<dl> 
 
<dd>(For use with <b>--alignments-only</b> or <b>--dump-samples</b>) File format to use when dumping raw alignments. Default FASTA.</dd>
</dl>
<p><b>--read-mods</b>, <b>-R</b> &lt;fname_list&gt; Read estimated models from list of filenames instead of generating alignments and estimating parameters. fname_list can be commadelimited list of files, or, if preceded by a '*', the name of a file containing the file names (one per line). Can be used to compute statistics for replicates that have been processed separately (see <b>--alignments-only</b>). When this option is used, the primary argument to the program (&lt;model_fname&gt;|&lt;msa_fname&gt;) will be ignored.</p>
<p><b>--output-average</b>, <b>-A</b> &lt;fname&gt; Output a tree model representing the average of all input models to the specified file.</p>
<p><b>--quiet</b>, <b>-q</b></p>
<dl> 
 
<dd>Proceed quietly.</dd>
</dl>
<p><b>--help</b>, <b>-h</b> Print this help message.</p> <h3>tree-building options</h3>
<p><b>--tree</b>, <b>-t</b> &lt;tree_fname&gt;|&lt;tree_string&gt; (Required if non-parametric and more than two species) Name of file or literal string defining tree topology.</p>
<p><b>--subst-mod</b>, <b>-s</b> JC69|F81|HKY85|REV|SSREV|UNREST|R2|R2S|U2|U2S|R3|R3S|U3|U3S</p>
<dl> 
<dt>(default REV).</dt> 
<dd>Nucleotide substitution model.</dd>
</dl>
<p><b>--nrates</b>, <b>-k</b> &lt;nratecats&gt; (default 1). Number of rate categories to use. Specifying a</p>
<dl> 
 
<dd>value of greater than one causes the discrete gamma model for rate variation to be used.</dd>
</dl>
<p><b>--EM</b>, <b>-E</b> Use EM rather than the BFGS quasi-Newton algorithm for parameter estimation.</p>
<p><b>--precision</b>, <b>-p</b> HIGH|MED|LOW</p>
<dl> 
 
<dd>(default HIGH) Level of precision to use in estimating model parameters.</dd>
</dl>
<p><b>--init-model</b>, <b>-M</b> &lt;mod_fname&gt;</p>
<dl> 
 
<dd>Initialize optimization procedure with specified tree model.</dd>
</dl>
<p><b>--init-random</b>, <b>-r</b></p>
<dl> 
 
<dd>Initialize parameters randomly.</dd>
</dl>
<p><b>--scale</b>,-P &lt;rho&gt; Scale input tree by factor rho before doing parametric simulations.</p>
<p><b>--subtree</b>,-S &lt;node&gt; For use with <b>--subtree-scale</b> and/or subtree-switch. Define</p>
<dl> 
 
<dd>subtree including all children of named node, including branch leading up to node.</dd>
</dl>
<p><b>--subtree-scale</b>,-l &lt;lambda&gt; Scale subtree defined with <b>--subtree</b> option by factor lambda.</p>
<p><b>--subtree-switch</b>,-w &lt;prob&gt;</p>
<dl> 
 
<dd>With given probability, randomly switch branches in tree from subtree to supertree and vice versa. Randomization is performed independently for each branch in every column of simulated data.</dd>
</dl>
<p><b>--scale-file</b>,-F &lt;file&gt; (For use with <b>--subtree</b> in parametric mode). Instead of using</p>
<p><b>--subtree-scale</b> or <b>--scale</b>, read in a tab-delimited file with three columns: numSite,scale,subtree_scale. For each row in the file phyloBoot will simulate the given number of sites with those scaling factors, and then will move on to the next row, so that the total number of sites is the sum of the first column.</p>
