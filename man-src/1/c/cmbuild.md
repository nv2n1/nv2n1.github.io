---
title: "cmbuild(1)"
name: "cmbuild"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmbuild/"
description: "cmbuild – construct covariance model(s) from structurally annotated RNA multiple sequence alignment(s)"
---

<p>cmbuild – construct covariance model(s) from structurally annotated RNA multiple sequence alignment(s)</p>
 <h2>SYNOPSIS</h2>
<pre><code>cmbuild [options] &lt;cmfile_out&gt; &lt;msafile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For each multiple sequence alignment in <i>&lt;msafile&gt;</i> build a covariance model and save it to a new file <i>&lt;cmfile_out&gt;.</i></p>

<p>The alignment file must be in Stockholm or SELEX format, and must contain consensus secondary structure annotation. <b>cmbuild</b> uses the consensus structure to determine the architecture of the CM.</p>

<p><i>&lt;msafile&gt;</i> may be '-' (dash), which means reading this input from <i>stdin</i> rather than a file. To use '-', you must also specify the alignment file format with <b>--informat</b><i> &lt;s&gt;</i><b>,</b> as in <b>--informat stockholm</b> (because of a current limitation in our implementation, MSA file formats cannot be autodetected in a nonrewindable input stream.)</p>

<p><i>&lt;cmfile_out&gt;</i> may not be '-' <i>(stdout),</i> because sending the CM file to <i>stdout</i> would conflict with the other text output of the program.</p>

<p>In addition to writing CM(s) to <i>&lt;cmfile_out&gt;,</i> <b>cmbuild</b> also outputs a single line for each model created to stdout. Each line has the following fields: &quot;aln&quot;: the index of the alignment used to build the CM; &quot;idx&quot;: the index of the CM in the <i>&lt;cmfile_out&gt;;</i> &quot;name&quot;: the name of the CM; &quot;nseq&quot;: the number of sequences in the alignment used to build the CM; &quot;eff_nseq&quot;: the effective number of sequences used to build the model; &quot;alen&quot;: the length of the alignment used to build the CM; &quot;clen&quot;: the number of columns from the alignment defined as consensus (match) columns; &quot;bps&quot;: the number of basepairs in the CM; &quot;bifs&quot;: the number of bifurcations in the CM; &quot;rel entropy: CM&quot;: the total relative entropy of the model divided by the number of consensus columns; &quot;rel entropy: HMM&quot;: the total relative entropy of the model ignoring secondary structure divided by the number of consensus columns. &quot;description&quot;: description of the model/alignment.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and available options.  </dd> 
<dt><b>-n</b><i> &lt;s&gt;</i></dt> 
<dd>Name the new CM <i>&lt;s&gt;.</i> The default is to use the name of the alignment (if one is present in the <i>&lt;msafile&gt;),</i> or, failing that, the name of the <i>&lt;msafile&gt;.</i> If <i>&lt;msafile&gt;</i> contains more than one alignment, <i>-n</i> doesn't work, and every alignment must have a name annotated in the <i>&lt;msafile&gt;</i> (as in Stockholm #=GF ID annotation).  </dd> 
<dt><b>-F</b></dt> 
<dd>Allow <i>&lt;cmfile_out&gt;</i> to be overwritten. Without this option, if <i>&lt;cmfile_out&gt;</i> already exists, <b>cmbuild</b> exits with an error.  </dd> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Direct the summary output to file <i>&lt;f&gt;,</i> rather than to <i>stdout.</i>  </dd> 
<dt><b>-O</b><i> &lt;f&gt;</i></dt> 
<dd>After each model is constructed, resave annotated source alignments to a file <i>&lt;f&gt;</i> in Stockholm format. Sequences are annoted with what relative sequence weights were assigned. The alignments are also annotated with a reference annotation line indicating which columns were assigned as consensus. If the source alignment had reference annotation (&quot;#=GC RF&quot;) it will be replaced with the consensus residue of the model for consensus columns and '.' for insert columns, unless the <b>--hand</b> option was used for specifying consensus positions, in which case it will be unchanged. Any sequences defined as fragments will be annotated as well, using only <b>~</b> characters before the first residue and after the final residue, unless the <b>--fraggiven</b> option was used. <p><b>--devhelp</b> Print help, as with <b>-h ,</b> but also include expert options that are not displayed with <b>-h .</b> These expert options are not expected to be relevant for the vast majority of users and so are not described in the manual page. The only resources for understanding what they actually do are the brief one-line descriptions output when <b>--devhelp</b> is enabled, and the source code.</p>  </dd>
</dl> <h2>OPTIONS CONTROLLING MODEL CONSTRUCTION</h2>
<dl> 
<dt><b>--fast</b></dt> 
<dd>Define consensus columns automatically as those that have a fraction &gt;= <b>symfrac</b> of residues as opposed to gaps. (See below for the <b>--symfrac</b> option.) This is the default.  </dd> 
<dt><b>--hand</b></dt> 
<dd>Use reference coordinate annotation (#=GC RF line, in Stockholm) to determine which columns are consensus, and which are inserts. Any non-gap character indicates a consensus column. (For example, mark consensus columns with &quot;x&quot;, and insert columns with &quot;.&quot;.) This option was called <b>--rf</b> in previous versions of Infernal (0.1 through 1.0.2).  </dd> 
<dt><b>--symfrac</b><i> &lt;x&gt;</i></dt> 
<dd>Define the residue fraction threshold necessary to define a consensus column when not using <b>--hand.</b> The default is 0.5. The symbol fraction in each column is calculated after taking relative sequence weighting into account. Setting this to 0.0 means that every alignment column will be assigned as consensus, which may be useful in some cases. Setting it to 1.0 means that only columns that include 0 gaps will be assigned as consensus. This option replaces the <b>--gapthresh</b><i> &lt;y&gt;</i> option from previous versions of Infernal (0.1 through 1.0.2), with <i>&lt;x&gt;</i> equal to (1.0 - <i>&lt;y&gt;).</i> For example to reproduce behavior for a command of <b>cmbuild --gapthresh 0.8</b> in a previous version, use <b>cmbuild --symfrac 0.2</b> with this version.  </dd> 
<dt><b>--fragthresh</b><i> &lt;x&gt;</i></dt> 
<dd>We only want to count terminal gaps as deletions if the aligned sequence is known to be full-length, not if it is a fragment (for instance, because only part of it was sequenced). A fragment is defined as any aligned sequence for which the fractional span, defined as its aligned length from its first to last residue divided by the total alignment length, is less than &quot;0.8&quot; (by default). Note that this differs from the way HMMER defines fragments (as of v3.3.2). Setting <b>--fragthresh</b><i> 0</i> will define no sequence as a fragment; you might want to do this if you know you have a carefully curated alignment of full-length sequences or want to mimic the behavior of older versions of Infernal (v1.1 to v1.1.4). Setting <b>--fragthresh</b><i> 1</i> will define all sequences as fragments. The <b>--fragnrfpos</b> and <b>--fraggiven</b> offer alternative ways to define fragments.  </dd> 
<dt><b>--fragnrfpos</b><i> &lt;n&gt;</i></dt> 
<dd>Define a sequence as a fragment if it has more than <i>&lt;n&gt;</i> gaps in terminal consensus positions at the 5' <b>or</b> 3' ends. This option can only be used in combination with the <b>--hand</b> option, and if it is used, the <b>--fragthresh</b> option is ignored.  </dd> 
<dt><b>--fraggiven</b></dt> 
<dd>Do not infer which sequences are fragments based on their lengths but <b>do</b> use fragment information in the input alignment, if there is any. For a sequence in the input alignment to be considered a fragment, all positions before (5' of) the first nucleotide and all positions after (3' of) the final nucleotide must be <b>~</b> symbols. Importantly, <b>~</b> symbols are not allowed anywhere else in the alignment.  </dd> 
<dt><b>--noss</b></dt> 
<dd>Ignore the secondary structure annotation, if any, in <i>&lt;msafile&gt;</i> and build a CM with zero basepairs. This model will be similar to a profile HMM and the <b>cmsearch</b> and <b>cmscan</b> programs will use HMM algorithms which are faster than CM ones for this model. Additionally, a zero basepair model need not be calibrated with <b>cmcalibrate</b> prior to running <b>cmsearch</b> with it. The <b>--noss</b> option must be used if there is no secondary structure annotation in <b>&lt;msafile&gt;.</b>  </dd> 
<dt><b>--rsearch</b><i> &lt;f&gt;</i></dt> 
<dd>Parameterize emission scores a la RSEARCH, using the RIBOSUM matrix in file <i>&lt;f&gt;.</i> With <b>--rsearch</b> enabled, all alignments in <i>&lt;msafile&gt;</i> must contain exactly one sequence or the <b>--call</b> option must also be enabled. All positions in each sequence will be considered consensus &quot;columns&quot;. Actually, the emission scores for these models will not be identical to RIBOSUM scores due of differences in the modelling strategy between Infernal and RSEARCH, but they will be as similar as possible. RIBOSUM matrix files are included with Infernal in the &quot;matrices/&quot; subdirectory of the top-level &quot;infernal-xxx&quot; directory. RIBOSUM matrices are substitution score matrices trained specifically for structural RNAs with separate single stranded residue and base pair substitution scores. For more information see the RSEARCH publication (Klein and Eddy, BMC Bioinformatics 4:44, 2003).  </dd> 
<dt><b>--consrf</b></dt> 
<dd>With <b>--hand</b> use the model's consensus sequence for the model reference annotation instead of the RF annotation from the input alignment.  </dd>
</dl> <h2>OTHER MODEL CONSTRUCTION OPTIONS</h2>
<dl> 
<dt><b>--null</b><i> &lt;f&gt;</i></dt> 
<dd>Read a null model from <i>&lt;f&gt;.</i> The null model defines the probability of each RNA nucleotide in background sequence, the default is to use 0.25 for each nucleotide. The format of null files is specified in the user guide.  </dd> 
<dt><b>--prior</b><i> &lt;f&gt;</i></dt> 
<dd>Read a Dirichlet prior from <i>&lt;f&gt;,</i> replacing the default mixture Dirichlet. The format of prior files is specified in the user guide.  </dd>
</dl>
<p>Use <b>--devhelp</b> to see additional, otherwise undocumented, model construction options.</p>
 <h2>OPTIONS CONTROLLING RELATIVE WEIGHTS</h2>
<p><b>cmbuild</b> uses an ad hoc sequence weighting algorithm to downweight closely related sequences and upweight distantly related ones. This has the effect of making models less biased by uneven phylogenetic representation. For example, two identical sequences would typically each receive half the weight that one sequence would. These options control which algorithm gets used.</p>

<dl> 
<dt><b>--wpb</b></dt> 
<dd>Use the Henikoff position-based sequence weighting scheme [Henikoff and Henikoff, J. Mol. Biol. 243:574, 1994]. This is the default.  </dd> 
<dt><b>--wgsc</b></dt> 
<dd>Use the Gerstein/Sonnhammer/Chothia weighting algorithm [Gerstein et al, J. Mol. Biol. 235:1067, 1994].  </dd> 
<dt><b>--wnone</b></dt> 
<dd>Turn sequence weighting off; e.g. explicitly set all sequence weights to 1.0.  </dd> 
<dt><b>--wgiven</b></dt> 
<dd>Use sequence weights as given in annotation in the input alignment file. If no weights were given, assume they are all 1.0. The default is to determine new sequence weights by the Gerstein/Sonnhammer/Chothia algorithm, ignoring any annotated weights.  </dd> 
<dt><b>--wblosum</b></dt> 
<dd>Use the BLOSUM filtering algorithm to weight the sequences, instead of the default GSC weighting. Cluster the sequences at a given percentage identity (see <b>--wid);</b> assign each cluster a total weight of 1.0, distributed equally amongst the members of that cluster.  </dd> 
<dt><b>--wid</b><i> &lt;x&gt;</i></dt> 
<dd>Controls the behavior of the <i>--wblosum</i> weighting option by setting the percent identity for clustering the alignment to <i>&lt;x&gt;.</i>  </dd>
</dl> <h2>OPTIONS CONTROLLING EFFECTIVE SEQUENCE NUMBER</h2>
<p>After relative weights are determined, they are normalized to sum to a total effective sequence number, <i>eff_nseq.</i> This number may be the actual number of sequences in the alignment, but it is almost always smaller than that. The default entropy weighting method <i>(--eent)</i> reduces the effective sequence number to reduce the information content (relative entropy, or average expected score on true homologs) per consensus position. The target relative entropy is controlled by a two-parameter function, where the two parameters are settable with <i>--ere</i> and <i>--esigma.</i></p>

<dl> 
<dt><b>--eent</b></dt> 
<dd>Use the entropy weighting strategy to determine the effective sequence number that gives a target mean match state relative entropy. This option is the default, and can be turned off with <b>--enone.</b> The default target mean match state relative entropy is 0.59 bits for models with at least 1 basepair and 0.38 bits for models with zero basepairs, but can be changed with <b>--ere.</b> The default of 0.59 or 0.38 bits is automatically changed if the total relative entropy of the model (summed match state relative entropy) is less than a cutoff, which is controlled by the <b>--esigma</b> option. If you really want to play with that option, consult the source code. Additionally, the effective sequence number cannot be larger than the number of sequences in the alignment, although this can be overridden to set the maximum possible effective sequence number with the <b>--emaxseq</b> option.  </dd> 
<dt><b>--enone</b></dt> 
<dd>Turn off the entropy weighting strategy. The effective sequence number is just the number of sequences in the alignment.  </dd> 
<dt><b>--ere</b><i> &lt;x&gt;</i></dt> 
<dd>Set the target mean match state relative entropy as <i>&lt;x&gt;.</i> By default the target relative entropy per match position is 0.59 bits for models with at least 1 basepair and 0.38 for models with zero basepairs.  </dd> 
<dt><b>--eminseq</b><i> &lt;x&gt;</i></dt> 
<dd>Define the minimum allowed effective sequence number as <i>&lt;x&gt;.</i>  </dd> 
<dt><b>--emaxseq</b><i> &lt;x&gt;</i></dt> 
<dd>Define the maximum allowed effective sequence number as <i>&lt;x&gt;.</i> This number can be larger than the number of sequences in the alignment.  </dd> 
<dt><b>--ehmmre</b><i> &lt;x&gt;</i></dt> 
<dd>Set the target HMM mean match state relative entropy as <i>&lt;x&gt;.</i> Entropy for basepairing match states is calculated using marginalized basepair emission probabilities.  </dd> 
<dt><b>--eset</b><i> &lt;x&gt;</i></dt> 
<dd>Set the effective sequence number for entropy weighting as <i>&lt;x&gt;.</i>  </dd>
</dl> <h2>OPTIONS CONTROLLING FILTER P7 HMM CONSTRUCTION</h2>
<p>For each CM that <b>cmbuild</b> constructs, an accompanying filter p7 HMM is built from the input alignment as well. These options control filter HMM construction:</p>

<dl> 
<dt><b>--p7ere</b><i> &lt;x&gt;</i></dt> 
<dd>Set the target mean match state relative entropy for the filter p7 HMM as <i>&lt;x&gt;.</i> By default the target relative entropy per match position is 0.38 bits.  </dd> 
<dt><b>--p7ml</b></dt> 
<dd>Use a maximum likelihood p7 HMM built from the CM as the filter HMM. This HMM will be as similar as possible to the CM (while necessarily ignorant of secondary structure).  </dd>
</dl>
<p>Use <b>--devhelp</b> to see additional, otherwise undocumented, filter HMM construction options.</p>
 <h2>OPTIONS CONTROLLING FILTER P7 HMM CALIBRATION</h2>
<p>After building each filter HMM, <b>cmbuild</b> determines appropriate E-value parameters to use during filtering in <b>cmsearch</b> and <b>cmscan</b> by sampling a set of sequences and searching them with each HMM filter configuration and algorithm.</p>
<p><b>--EmN</b><i> &lt;n&gt;</i> Set the number of sampled sequences for local MSV filter HMM calibration to <i>&lt;n&gt;.</i> 200 by default.</p>
<p><b>--EvN</b><i> &lt;n&gt;</i> Set the number of sampled sequences for local Viterbi filter HMM calibration to <i>&lt;n&gt;.</i> 200 by default.</p>
<p><b>--ElfN</b><i> &lt;n&gt;</i> Set the number of sampled sequences for local Forward filter HMM calibration to <i>&lt;n&gt;.</i> 200 by default.</p>
<p><b>--EgfN</b><i> &lt;n&gt;</i> Set the number of sampled sequences for glocal Forward filter HMM calibration to <i>&lt;n&gt;.</i> 200 by default.</p>

<p>Use <b>--devhelp</b> to see additional, otherwise undocumented, filter HMM calibration options.</p>
 <h2>OPTIONS FOR REFINING THE INPUT ALIGNMENT</h2>
<dl> 
<dt><b>--refine</b><i> &lt;f&gt;</i></dt> 
<dd>Attempt to refine the alignment before building the CM using expectation-maximization (EM). A CM is first built from the initial alignment as usual. Then, the sequences in the alignment are realigned optimally (with the HMM banded CYK algorithm, optimal means optimal given the bands) to the CM, and a new CM is built from the resulting alignment. The sequences are then realigned to the new CM, and a new CM is built from that alignment. This is continued until convergence, specifically when the alignments for two successive iterations are not significantly different (the summed bit scores of all the sequences in the alignment changes less than 1% between two successive iterations). The final alignment (the alignment used to build the CM that gets written to <i>&lt;cmfile_out&gt;)</i> is written to <i>&lt;f&gt;.</i>  </dd> 
<dt><b>-l</b></dt> 
<dd>With <b>--refine,</b> turn on the local alignment algorithm, which allows the alignment to span two or more subsequences if necessary (e.g. if the structures of the query model and target sequence are only partially shared), allowing certain large insertions and deletions in the structure to be penalized differently than normal indels. The default is to globally align the query model to the target sequences.  </dd> 
<dt><b>--gibbs</b></dt> 
<dd>Modifies the behavior of <b>--refine</b> so Gibbs sampling is used instead of EM. The difference is that during the alignment stage the alignment is not necessarily optimal, instead an alignment (parsetree) for each sequences is sampled from the posterior distribution of alignments as determined by the Inside algorithm. Due to this sampling step <b>--gibbs</b> is non-deterministic, so different runs with the same alignment may yield different results. This is not true when <b>--refine</b> is used without the <b>--gibbs</b> option, in which case the final alignment and CM will always be the same. When <b>--gibbs</b> is enabled, the <b>--seed &lt;n&gt;</b> option can be used to seed the random number generator predictably, making the results reproducible. The goal of the <b>--gibbs</b> option is to help expert RNA alignment curators refine structural alignments by allowing them to observe alternative high scoring alignments.  </dd> 
<dt><b>--seed</b><i> &lt;n&gt;</i></dt> 
<dd>Seed the random number generator with <i>&lt;n&gt;,</i> an integer &gt;= 0. This option can only be used in combination with <b>--gibbs.</b> If <i>&lt;n&gt;</i> is nonzero, stochastic sampling of alignments will be reproducible; the same command will give the same results. If <i>&lt;n&gt;</i> is 0, the random number generator is seeded arbitrarily, and stochastic samplings may vary from run to run of the same command. The default seed is 0.  </dd> 
<dt><b>--cyk</b></dt> 
<dd>With <b>--refine,</b> align with the CYK algorithm. By default the optimal accuracy algorithm is used. There is more information on this in the <b>cmalign</b> manual page.  </dd> 
<dt><b>--notrunc</b></dt> 
<dd>With <b>--refine,</b> turn off the the truncated alignment algorithm. There is more information on this in the <b>cmalign</b> manual page.  </dd> 
<dt><b>--miss</b></dt> 
<dd>With <b>--refine,</b> in the final alignment and each intermediate alignment, consider all sequences with terminal gaps as fragments for purposes of building models from those alignments. You may want to do this if you have many sequences that are not full length, e.g. fragmentary because only part of it was sequenced.  </dd>
</dl>
<p>Use <b>--devhelp</b> to see additional, otherwise undocumented, alignment refinement options as well as other output file options and options for building multiple models for a single alignment.</p>
 <h2>SEE ALSO</h2>
<p>See <b>infernal(1)</b> for a master man page with a list of all the individual man pages for programs in the Infernal package.</p>

<p>For complete documentation, see the user guide that came with your Infernal distribution (Userguide.pdf); or see the Infernal web page (http://eddylab.org/infernal/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your Infernal source distribution, or see the Infernal web page (http://eddylab.org/infernal/).</p>
 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
