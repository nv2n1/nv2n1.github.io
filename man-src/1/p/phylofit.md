---
title: "phyloFit(1)"
name: "phylofit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phylofit/"
description: "phyloFit – Fits one or more tree models to a multiple alignment of DNA"
---

<p>phyloFit – Fits one or more tree models to a multiple alignment of DNA</p> <h2>DESCRIPTION</h2>
<p>Fits one or more tree models to a multiple alignment of DNA sequences by maximum likelihood, using the specified tree topology and substitution model. If categories of sites are defined via <b>--features</b> and <b>--catmap</b> (see below), then a separate model will be estimated for each category. A description of each model will be written to a separate file, with the suffix &quot;.mod&quot;. These .mod files minimally include a substitution rate matrix, a tree with branch lengths, and estimates of nucleotide equilibrium frequencies. They may also include information about parameters for modeling rate variation.</p> <h2>SYNOPSIS</h2>
<p>phyloFit [OPTIONS] &lt;msa_fname&gt;</p><p>&lt;msa_fname&gt; should be a multiple alignment in FASTA format or one of several alternative formats (see --msa-format). For backward compatibility, this argument may be preceded by '-m' or '--msa'. Note that --tree is required in most cases. By default, all output files will have the prefix "phyloFit" (see --out-root).</p><h2>EXAMPLE</h2>
<p>(If you're like me, you want some basic examples first, and a list of all options later.)</p>
<p>1. Compute the distance between two aligned sequences (in FASTA file pair.fa) under the REV model.</p>
<dl> 
 
<dd>phyloFit pair.fa</dd>
</dl>
<p>(output is to phyloFit.mod; distance in substitutions per site appears in the TREE line in the output file)</p>
<p>2. Fit a phylogenetic model to an alignment of human, chimp, mouse, and rat sequences. Use the HKY85 substitution model. Write output to files with prefix &quot;myfile&quot;.</p>
<dl> 
 
<dd>phyloFit <b>--tree</b> &quot;((human,chimp),(mouse,rat))&quot; <b>--subst-mod</b> HKY85 <b>--out-root</b> myfile primate-rodent.fa</dd>
</dl>
<p>3. As above, but use the discrete-gamma model for rate variation, with 4 rate categories.</p>
<dl> 
 
<dd>phyloFit <b>--tree</b> &quot;((human,chimp),(mouse,rat))&quot; <b>--subst-mod</b> HKY85 <b>--out-root</b> myfile <b>--nrates</b> 4 primate-rodent.fa</dd>
</dl>
<p>4. As above, but use genome-wide data, stored in the compact &quot;sufficient-statistics&quot; format (can be produced with &quot;msa_view <b>-o</b> SS&quot;).</p>
<dl> 
 
<dd>phyloFit <b>--tree</b> &quot;((human,chimp),(mouse,rat))&quot; <b>--subst-mod</b> HKY85 <b>--out-root</b> myfile <b>--nrates</b> 4 <b>--msa-format</b> SS primate-rodent.ss</dd>
</dl>
<p>5. Fit a context-dependent phylogenetic model (U2S) to an alignment of human, mouse, and rat sequences. Use an EM algorithm for parameter optimization and relax the convergence criteria a bit (recommended with context-dependent models). Write a log file for the optimization procedure. Consider only non-overlapping pairs of sites.</p>
<dl> 
 
<dd>phyloFit <b>--tree</b> &quot;(human,(mouse,rat))&quot; <b>--subst-mod</b> U2S <b>--EM</b> <b>--precision</b> MED <b>--non-overlapping</b> <b>--log</b> u2s.log <b>--out-root</b> hmr-u2s hmr.fa</dd>
</dl>
<p>6. As above, but allow overlapping pairs of sites, and compute likelihoods by assuming Markov-dependence of columns (see Siepel &amp; Haussler, 2004). The EM algorithm can no longer be used (optimization will be much slower).</p>
<dl> 
 
<dd>phyloFit <b>--tree</b> &quot;(human,(mouse,rat))&quot; <b>--subst-mod</b> U2S <b>--precision</b> MED <b>--log</b> u2s-markov.log <b>--markov</b> hmr.fa</dd>
</dl>
<p>7. Compute a likelihood using parameter estimates obtained in (5) and an assumption of Markov dependence. This provides a lower bound on the likelihood of the Markov-dependent model.</p>
<dl> 
 
<dd>phyloFit <b>--init-model</b> hmr-u2s.mod <b>--lnl</b> <b>--markov</b> hmr.fa</dd>
</dl>
<p>8. Given an alignment of several mammalian sequences (mammals.fa), a tree topology (tree.nh), and a set of gene annotations in GFF (genes.gff), fit separate models to sites in 1st, 2nd, and 3rd codon positions. Use the REV substitution model. Assume coding regions have feature type 'CDS'.</p>
<dl> 
 
<dd>phyloFit <b>--tree</b> tree.nh <b>--features</b> genes.gff <b>--out-root</b> mammals-rev <b>--catmap</b> &quot;NCATS = 3; CDS 1-3&quot; <b>--do-cats</b> 1,2,3 mammals.fa</dd>
</dl>
<p>(output will be to mammals-rev.cds-1.mod, mammals-rev.cds-2.mod, and mammals-rev.cds-3.mod)</p> <h2>OPTIONS</h2>
<p><b>--tree</b>, <b>-t</b> &lt;tree_fname&gt;|&lt;tree_string&gt;</p>
<dl> 
 
<dd>(Required if more than three species, or more than two species and a non-reversible substitution model, e.g., UNREST, U2, U3) Name of file or literal string defining tree topology. Tree must be in Newick format, with the label at each leaf equal to the index or name of the corresponding sequence in the alignment (indexing begins with 1). Examples: <b>--tree</b> &quot;(1,(2,3))&quot;, <b>--tree</b> &quot;(human,(mouse,rat))&quot;. Currently, the topology must be rooted. When a reversible substitution model is used, the root is ignored during the optimization procedure.</dd>
</dl>
<p><b>--subst-mod</b>, <b>-s</b> JC69|F81|HKY85|HKY85+Gap|REV|SSREV|UNREST|R2|R2S|U2|U2S|R3|R3S|U3|U3S</p>
<dl> 
<dt>(default REV).</dt> 
<dd>Nucleotide substitution model. JC69, F81, HKY85</dd>
<dd>REV, and UNREST have the usual meanings (see, e.g., Yang, Goldman, and Friday, 1994). SSREV is a strand-symmetric version of REV. HKY85+Gap is an adaptation of HKY that treats gaps as a fifth character (courtesy of James Taylor). The others, all considered &quot;context-dependent&quot;, are as defined in Siepel and Haussler, 2004. The options <b>--EM</b> and <b>--precision</b> MED are recommended with context-dependent models (see below).</dd></dl>
<p><b>--msa-format</b>, <b>-i</b> FASTA|PHYLIP|MPM|MAF|SS (default is to guess format from file contents) Alignment format. FASTA is as usual. PHYLIP is compatible with the formats used in the PHYLIP and PAML packages. MPM is the format used by the MultiPipMaker aligner and some other of Webb Miller's older tools. MAF (&quot;Multiple Alignment Format&quot;) is used by MULTIZ/TBA and the UCSC Genome Browser. SS is a simple format describing the sufficient statistics for phylogenetic inference (distinct columns or tuple of columns and their counts). Note that the program &quot;msa_view&quot; can be used for file conversion.</p>
<p><b>--out-root</b>, <b>-o</b> &lt;output_fname_root&gt; (default &quot;phyloFit&quot;). Use specified string as root filename for all files created.</p>
<p><b>--min-informative</b>, <b>-I</b> &lt;ninf_sites&gt;</p>
<dl> 
 
<dd>Require at least &lt;ninf_sites&gt; &quot;informative&quot; sites <b>--</b> i.e., sites at which at least two non-gap and non-missing-data ('N' or '*') characters are present. Default is 50.</dd>
</dl>
<p><b>--gaps-as-bases</b>, <b>-G</b> Treat alignment gap characters ('-') like ordinary bases. By</p>
<dl> 
 
<dd>default, they are treated as missing data.</dd>
</dl>
<p><b>--ignore-branches</b>, <b>-b</b> &lt;branches&gt;</p>
<dl> 
 
<dd>Ignore specified branches in likelihood computations and parameter estimation, and treat the induced subtrees as independent. Can be useful for likelihood ratio tests. The argument &lt;branches&gt; should be a comma-separated list of nodes in the tree, indicating the branches above these nodes, e.g., human-chimp,cow-dog. (See tree_doctor <b>--name-ancestors</b> regarding names for ancestral nodes.) This option does not currently work with <b>--EM</b>.</dd>
</dl>
<p><b>--quiet</b>, <b>-q</b> Proceed quietly.</p>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this help message. (Options for controlling and monitoring the optimization procedure)</dd>
</dl>
<p><b>--lnl</b>, <b>-L</b></p>
<dl> 
 
<dd>(for use with <b>--init-model</b>) Simply evaluate the log likelihood of the specified tree model, without performing any further optimization. Can be used with <b>--post-probs</b>, <b>--expected-subs</b>, and <b>--expected-total-subs</b>.</dd>
</dl>
<p><b>--EM</b>, <b>-E</b></p>
<dl> 
 
<dd>Fit model(s) using EM rather than the BFGS quasi-Newton algorithm (the default).</dd>
</dl>
<p><b>--precision</b>, <b>-p</b> HIGH|MED|LOW</p>
<dl> 
 
<dd>(default HIGH) Level of precision to use in estimating model parameters. Affects convergence criteria for iterative algorithms: higher precision means more iterations and longer execution time.</dd>
</dl>
<p><b>--log</b>, <b>-l</b> &lt;log_fname&gt;</p>
<dl> 
 
<dd>Write log to &lt;log_fname&gt; describing details of the optimization procedure.</dd>
</dl>
<p><b>--init-model</b>, <b>-M</b> &lt;mod_fname&gt; Initialize with specified tree model. By choosing good</p>
<dl> 
 
<dd>starting values for parameters, it is possible to reduce execution time dramatically. If this option is chosen, <b>--tree</b> is not allowed. The substitution model used in the given model will be used unless <b>--subst-mod</b> is also specified. Note: currently only one mod_fname may be specified; it will be used for all categories.</dd>
</dl>
<p><b>--init-random</b>, <b>-r</b> Initialize parameters randomly. Can be used multiple times to test</p>
<dl> 
 
<dd>whether the m.l.e. is real.</dd>
</dl>
<p><b>--seed</b>, <b>-D</b> &lt;seed&gt;</p>
<dl> 
 
<dd>Provide a random number seed for choosing initial parameter values (usually with <b>--init-random</b>, though random values are used in some other cases as well). Should be an integer &gt;=1. If not provided, seed is chosen based on current time.</dd>
</dl>
<p><b>--init-parsimony</b>, <b>-y</b> Initialize branch lengths using parsimony counts for given data. Only currently implemented for models with single character state (ie, not di- or tri-nucleotides). Other <b>--init</b> options such as <b>--init-random</b> or <b>--init-model</b> can be used in conjunction to initialize substitution matrix parameters.</p>
<p><b>--print-parsimony</b>, <b>-Y</b> &lt;filename&gt;</p>
<dl> 
<dt>Print parsimony score to given file, and quit.</dt> 
<dd>(Does not optimize</dd>
<dd>or report likelihoods).</dd></dl>
<p><b>--clock</b>, <b>-z</b> Assume a molecular clock in estimation. Causes the distances to all descendant leaves to be equal for each ancestral node and cuts the number of free branch-length parameters roughly in half.</p>
<p><b>--scale-only</b>, <b>-B</b></p>
<dl> 
 
<dd>(for use with <b>--init-model</b>) Estimate only the scale of the tree, rather than individual branch lengths (branch proportions fixed). Equilibrium frequencies and rate-matrix parameters will still be estimated unless <b>--no-freqs</b> and <b>--no-rates</b> are used.</dd>
</dl>
<p><b>--scale-subtree</b>, <b>-S</b> &lt;node_name&gt; (for use with <b>--scale-only</b>) Estimate separate scale factors for subtree beneath identified node and rest of tree. The branch leading to the subtree is included with the subtree. If &quot;:loss&quot; or &quot;:gain&quot; is appended to &lt;node_name&gt;, subtree scale is constrained to be greater than or less than (respectively) scale for rest of tree.</p>
<p><b>--estimate-freqs</b>, <b>-F</b></p>
<dl> 
 
<dd>Estimate equilibrium frequencies by maximum likelihood, rather than approximating them by the relative frequencies in the data. If using the SSREV model, this option implies <b>--sym-freqs</b>.</dd>
</dl>
<p><b>--sym-freqs</b>, <b>-W</b></p>
<dl> 
 
<dd>Estimate equilibrium frequencies, assuming freq(A)=freq(T) and freq(C)=freq(G). This only works for an alphabet ACGT (and possibly gap). This option implies <b>--estimate-freqs</b>.</dd>
</dl>
<p><b>--no-freqs</b>, <b>-f</b></p>
<dl> 
 
<dd>(for use with <b>--init-model</b>) Do not estimate equilibrium frequencies; just use the ones from the given tree model.</dd>
</dl>
<p><b>--no-rates</b>, <b>-n</b></p>
<dl> 
 
<dd>(for use with <b>--init-model</b>) Do not estimate rate-matrix parameters; just use the ones from the given tree model.</dd>
</dl>
<p><b>--ancestor</b>, <b>-A</b> &lt;seqname&gt; Treat specified sequence as the root of the tree. The tree topology must define this sequence to be a child of the root (in practice, the branch from the root to the specified sequence will be retained, but will be constrained to have length zero).</p>
<p><b>--error</b>, <b>-e</b> &lt;filename&gt;</p>
<dl> 
 
<dd>For each parameter, report estimate, variance, and 95%% confidence interval, printed to given filename, one parameter per line.</dd>
</dl>
<p><b>--no-opt</b>, <b>-O</b> &lt;param_list&gt; Hold parameters listed in comma-separated param_list constant at initial values. This applies only to the &quot;main&quot; model, and not to any models defined with the <b>--alt-mod</b> option. Param list can contain values such as &quot;branches&quot; to hold branch lengths constant, &quot;ratematrix&quot;, &quot;backgd&quot;, or &quot;ratevar&quot; to hold entire rate matrix, equilibrium frequencies, or rate variation parameters constant (respectively). There are also substitution model-specific parameters such as &quot;kappa&quot; (transition/transversion rate ratio). Note: to hold certain branches constant, but optimize others, put an exclamation point in the newick-formatted tree after the branch lengths that should be held constant. This can be useful for enforcing a star-phylogeny. However, note that the two branches coming from root of tree are treated as one. So they should both be held constant, or not held constant. This option does *not* work with <b>--scale-only</b> or <b>--clock</b>.</p>
<p><b>--bound</b> &lt;param_name[lower_bound,upper_bound]&gt; Set boundaries for parameter. lower_bound or upper_bound may be empty string to keep default. For example <b>--bound</b> gc_param[1,] will</p>
<dl> 
 
<dd>set the lower bound for gc_param to 1 (keeping upper bound at infinity), for a GC model. Only applies to parameters for model in the &quot;main&quot; tree, but similar syntax can be used within the <b>--alt-mod</b> arguments. Can be used multiple times to set boundaries for different parameters.</dd>
</dl>
<p><b>--selection</b> &lt;selection_param&gt;</p>
<dl> 
 
<dd>Use selection in the model (is also implied if <b>--init-model</b> is used and contains selection parameter). Selection scales rate matrix entries by selection_param/(1-exp(<b>-selection-param</b>)); this is done after rate matrix is scaled to set expected number of substitutions per unit time to 1. If using codon models selection acts only on nonysynonymous mutations. (Options for modeling rate variation)</dd>
</dl>
<p><b>--nrates</b>, <b>-k</b> &lt;nratecats&gt; (default 1). Number of rate categories to use. Specifying a</p>
<dl> 
 
<dd>value of greater than one causes the discrete gamma model for rate variation to be used (Yang, 1994).</dd>
</dl>
<p><b>--alpha</b>, <b>-a</b> &lt;alpha&gt; (for use with <b>--nrates</b>). Initial value for alpha, the shape parameter of the gamma distribution. Default is 1.</p>
<p><b>--rate-constants</b>, <b>-K</b> &lt;rate_consts&gt;</p>
<dl> 
 
<dd>Use a non-parameteric mixture model for rates, instead of assuming a gamma distribution. The argument &lt;rate_consts&gt; must be a comma-delimited list explicitly defining the rate constants to be used. The &quot;weight&quot; (mixing proportion) associated with each rate constant will be estimated by EM (this option implies <b>--EM</b>). If <b>--alpha</b> is used with this option, then the mixing proportions will be initialized to reflect a gamma distribution with the specified shape parameter. (Options for separate handling of sites in different annotation categories)</dd>
</dl>
<p><b>--features</b>, <b>-g</b> &lt;fname&gt;</p>
<dl> 
 
<dd>Annotations file (GFF or BED format) describing features on one or more sequences in the alignment. Together with a category map (see <b>--catmap</b>), will be taken to define site categories, and a separate model will be estimated for each category. If no category map is specified, a category will be assumed for each type of feature, and they will be numbered in the order of appearance of the features. Features are assumed to use the coordinate frame of the first sequence in the alignment and should be non-overlapping (see 'refeature <b>--unique</b>').</dd>
</dl>
<p><b>--catmap</b>, <b>-c</b> &lt;fname&gt;|&lt;string&gt;</p>
<dl> 
 
<dd>(optionally use with <b>--features</b>) Mapping of feature types to category numbers. Can either give a filename or an &quot;inline&quot; description of a simple category map, e.g., <b>--catmap</b> &quot;NCATS = 3 ; CDS 1-3&quot; or <b>--catmap</b> &quot;NCATS = 1 ; UTR 1&quot;. Note that category 0 is reserved for &quot;background&quot; (everything that is not described by a defined feature type).</dd>
</dl>
<p><b>--do-cats</b>, <b>-C</b> &lt;cat_list&gt;</p>
<dl> 
 
<dd>(optionally use with <b>--features</b>) Estimate models for only the specified categories (comma-delimited list categories, by name or numbera). Default is to fit a model for every category.</dd>
</dl>
<p><b>--reverse-groups</b>, <b>-R</b> &lt;tag&gt;</p>
<dl> 
 
<dd>(optionally use with <b>--features</b>) Group features by &lt;tag&gt; (e.g., &quot;transcript_id&quot; or &quot;exon_id&quot;) and reverse complement segments of the alignment corresponding to groups on the reverse strand. Groups must be non-overlapping (see refeature <b>--unique</b>). Useful with categories corresponding to strand-specific phenomena (e.g., codon positions). (Options for context-dependent substitution models)</dd>
</dl>
<p><b>--markov</b>, <b>-N</b></p>
<dl> 
 
<dd>(for use with context-dependent substitutions models and not available with <b>--EM</b>.) Assume Markov dependence of alignment columns, and compute the conditional probability of each column given its N-1 predecessors using the two-pass algorithm described by Siepel and Haussler (2004). (Here, N is the &quot;order&quot; of the model, as defined by <b>--subst-mod</b>; e.g., N=1 for REV, N=2 for U2S, N=3 for U3S.) The alternative (the default) is simply to work with joint probabilities of tuples of columns. (You can ensure that these tuples are non-overlapping with the <b>--non-overlapping</b> option.) The use of joint probabilities during parameter estimation allows the use of the <b>--EM</b> option and can be much faster; in addition, it appears to produce nearly equivalent estimates. If desired, parameters can be estimated without <b>--markov</b>, and then the likelihood can be evaluated using <b>--lnl</b> and <b>--markov</b> together. This gives a lower bound on the likelihood of the Markov-dependent model.</dd>
</dl>
<p><b>--non-overlapping</b>, <b>-V</b> (for use with context-dependent substitution models; not compatible with <b>--markov</b>, <b>--features</b>, or <b>--msa-format</b> SS) Avoid using overlapping tuples of sites in parameter estimation. If a dinucleotide model is selected, every other tuple will be considered, and if a nucleotide triplet model is selected, every third tuple will be considered. This option cannot be used with an alignment represented only by unordered sufficient statistics. (Option for lineage-specific models)</p>
<p><b>--label-branches</b> branch1,branch2,branch3...:label</p>
<dl> 
 
<dd>Create a group of branches by giving a set of branches a single label. The label should be a word which does not contain special characters (in particular, no spaces, brackets, parentheses, pound signs, commas, or colons). The label is for use with <b>--alt-model</b> option below, so that an alternate model can be defined for a set of branches. A branch is specified by the name of the node which is a descendant of that branch.</dd> 
 
<dd>For example, <b>--label-branches</b> hg18,chimp,hg18-chimp:HC will apply the label &quot;HC&quot; to the hg18,chimp,and hg18-chimp branches in the following tree: (((hg18,chimp)hg18-chimp, (mouse,rat)mouse-rat)</dd> 
 
<dd>The same label could be defined without using <b>--label-branches</b> by specifying the tree (either on the command-line or within init-model) as follows: (((hg18 # HC, chimp #HC)#HC, (mouse,rat))</dd>
</dl>
<p><b>--label-subtree</b> node[+]:label Similar to label-branches, except labels the entire subtree of the named node. If the node name is followed by a &quot;+&quot; sign, then includes the branch leading up to the node in the subtree.</p>
<p><b>--alt-model</b>, <b>-d</b> &lt;label:(model|param_list)&gt; Create a lineage-specific substitution model on a group of branches. The group is defined by a label, which can be specified within the tree string (using the # sign notation), or by using the <b>--label-branches</b> or <b>--label-subtree</b> arguments. If the alt-model applies to only a single branch, labelling is not necessary and the name of the node descending from the branch can be used instead. See <b>--label-branches</b> above for more details on labelling groups of branches. If a name of a substitution model (HKY85, REV, UNREST, etc) is given after the colon, then this model will be used for the group of branches, and parameters relevant to the model will be estimated separately in this group. This model may be different (or the same) as the model used in the rest of the tree, but it must have the same number of states and be of the same order as the model used for the rest of the tree.</p>
<dl> 
 
<dd>Alternately, a list of parameter names can be given after the colon. In this case, the same substitution model will be used for the entire tree, but the parameters listed will be estimated separately in the specified group of branches.</dd> 
 
<dd>The parameter names are model-specific, and include &quot;kappa&quot; for HKY models, &quot;alpha&quot; for GC models, &quot;ratematrix&quot; to specify all rate-matrix parameters in general models, and &quot;backgd&quot; for the equilibrium background frequencies. The parameter names may optionally be followed by boundaries in square brackets to specify parameter bounds, as described in <b>--bound</b> option.</dd> 
 
<dd>The <b>--alt-model</b> argument may be used multiple times, if one wishes to (for example) optimize a parameter independently on several different groups of branches. Example: phyloFit align.fa <b>--subst-mod</b> HKY85 \ <b>--tree</b> &quot;(human, (mouse#MR, rat#MR)#MR, cow)&quot;\ <b>--alt-model</b> &quot;MR:kappa[0, 1]&quot;</dd> 
 
<dd>will estimate the HKY85 parameter kappa separately on the mouse/rat subtree, and constrain kappa between 0 and 1. The quotes are often necessary to prevent the square brakcets from being parsed by the shell. The same model could be achieved with:</dd> 
 
<dd>phyloFit align.fa <b>--subst-mod</b> HKY85 \ <b>--tree</b> &quot;(human, (mouse,rat)mouse-rat, cow)&quot;\ <b>--label-branches</b> mouse,rat,mouse-rat:MR \ <b>--alt-model</b> &quot;MR:kappa[0,1]&quot; or</dd> 
 
<dd>phyloFit align.fa <b>--subst-mod</b> HKY85 \ <b>--tree</b> &quot;(human, (mouse,rat)mouse-rat, cow)&quot; \ <b>--label-subtree</b> &quot;mouse-rat+:MR&quot; \ <b>--alt-model</b> &quot;MR:kappa[0,1]&quot;</dd> 
 
<dd>(Options for posterior probabilities)</dd>
</dl>
<p><b>--post-probs</b>, <b>-P</b></p>
<dl> 
 
<dd>Output posterior probabilities of all bases at all ancestral nodes. Output will be to auxiliary file(s) with suffix &quot;.postprobs&quot;.</dd>
</dl>
<p><b>--expected-subs</b>, <b>-X</b></p>
<dl> 
 
<dd>Output posterior expected number of substitutions on each branch at each site, summed across all types of substitutions. Output will be to auxiliary file(s) with suffix &quot;.expsub&quot;.</dd>
</dl>
<p><b>--expected-subs-col</b>, <b>-J</b></p>
<dl> 
 
<dd>Output posterior expected number of substitutions of each type on each branch, for each site. Output will be to auxiliary file(s) with suffix .expcolsub</dd>
</dl>
<p><b>--expected-total-subs</b>, <b>-Z</b></p>
<dl> 
 
<dd>Output posterior expected number of substitutions of each type on each branch, summed across all sites. Output will be to auxiliary file(s) with suffix &quot;.exptotsub&quot;.</dd>
</dl>
<p><b>--column-probs</b>, <b>-U</b></p>
<dl> 
<dt>(for use with <b>-init-model</b>; implies <b>--lnl</b>)</dt> 
<dd>Output a separate log</dd> 
<dt>probability for each type of column in the input.</dt> 
<dd>Output will</dd> 
<dt>be to a file with suffix &quot;.colprobs&quot;.</dt> 
<dd>Values are log base 2.</dd>
<dd>(Options for estimation in sliding window)</dd></dl>
<p><b>--windows</b>, <b>-w</b> &lt;size,shift&gt; Apply a sliding window to the alignment, and fit a separate tree to each window. Arguments specify size of window and amount by which to shift it on each iteration, both in bases of the first sequence in the alignment (assumed to be the reference sequence). Separate versions of all output files will be created for each window.</p>
<p><b>--windows-explicit</b>, <b>-v</b> &lt;window_coord_list&gt; Like <b>--windows</b>, except that all start and end coordinates must be explicitly specified. Each successive pair of numbers is interpreted as defining the start and end of a window. Can be used with a two-column file and the '*' operator, e.g., <b>--windows-explicit</b> '*mycoords'.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>A. Siepel and D. Haussler.</dt> 
<dd>2004. Phylogenetic estimation of context-dependent substitution rates by maximum likelihood. Mol. Biol. Evol., 21:468-488.</dd> 
<dt>Z. Yang, N. Goldman, and A. Friday.</dt> 
<dd>1994. Comparison of models for nucleotide substution used in maximum likelihood phylogenetic estimation. Mol. Biol. Evol., 11:316-324.</dd> 
<dt>Z. Yang. 1994. Maximum likelihood phylogenetic estimation from</dt> 
<dd>DNA sequences with variable rates over sites: approximate methods. J. Mol. Evol., 39:306-314.</dd>
</dl>
