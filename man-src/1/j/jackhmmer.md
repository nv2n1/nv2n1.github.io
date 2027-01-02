---
title: "jackhmmer(1)"
name: "jackhmmer"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jackhmmer/"
description: "jackhmmer – iteratively search sequence(s) against a sequence database"
---

<p>jackhmmer – iteratively search sequence(s) against a sequence database</p>
 <h2>SYNOPSIS</h2>
<pre><code>jackhmmer [options] seqfile seqdb</code></pre><h2>DESCRIPTION</h2>
<p><b>jackhmmer</b> iteratively searches each query sequence in <i>seqfile</i> against the target sequence(s) in <i>seqdb</i>. The first iteration is identical to a <b>phmmer</b> search. For the next iteration, a multiple alignment of the query together with all target sequences satisfying inclusion thresholds is assembled, a profile is constructed from this alignment (identical to using <b>hmmbuild</b> on the alignment), and profile search of the <i>seqdb</i> is done (identical to an <b>hmmsearch</b> with the profile).</p>

<p>The query <i>seqfile</i> may be '-' (a dash character), in which case the query sequences are read from a stdin pipe instead of from a file.</p>
<p>The <i>seqdb</i> needs to be a 'normal' sequence file. It cannot be read from a stdin stream, because <b>jackhmmer</b> needs to do multiple passes over the database. It cannot be a compressed (gzipped) file either, because we treat gzipped files essentially as stdin streams, calling an external decompression program.</p>

<p>The output format is designed to be human-readable, but is often so voluminous that reading it is impractical, and parsing it is a pain. The <b>--tblout</b> and <b>--domtblout</b> options save output in simple tabular formats that are concise and easier to parse. The <b>-o</b> option allows redirecting the main output, including throwing it away in /dev/null.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.  </dd> 
<dt><b>-N</b><i> &lt;n&gt;</i></dt> 
<dd>Set the maximum number of iterations to <i>&lt;n&gt;</i>. The default is 5. If N=1, the result is equivalent to a <b>phmmer</b> search.     </dd>
</dl> <h2>OPTIONS CONTROLLING OUTPUT</h2>
<p>By default, output for each iteration appears on stdout in a somewhat human readable, somewhat parseable format. These options allow redirecting that output or saving additional kinds of output to files, including checkpoint files for each iteration.</p>

<dl> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Direct the human-readable output to a file <i>&lt;f&gt;</i>.  </dd> 
<dt><b>-A</b><i> &lt;f&gt;</i></dt> 
<dd>After the final iteration, save an annotated multiple alignment of all hits satisfying inclusion thresholds (also including the original query) to <i>&lt;f&gt;</i> in Stockholm format.  </dd> 
<dt><b>--tblout</b><i> &lt;f&gt;</i></dt> 
<dd>After the final iteration, save a tabular summary of top sequence hits to <i>&lt;f&gt;</i> in a readily parseable, columnar, whitespace-delimited format.  </dd> 
<dt><b>--domtblout</b><i> &lt;f&gt;</i></dt> 
<dd>After the final iteration, save a tabular summary of top domain hits to <i>&lt;f&gt;</i> in a readily parseable, columnar, whitespace-delimited format.  </dd> 
<dt><b>--chkhmm</b><i> prefix</i></dt> 
<dd>At the start of each iteration, checkpoint the query HMM, saving it to a file named <i>prefix</i><b>-</b><i>n</i><b>.hmm</b> where <i>n</i> is the iteration number (from 1..N).  </dd> 
<dt><b>--chkali</b><i> prefix</i></dt> 
<dd>At the end of each iteration, checkpoint an alignment of all domains satisfying inclusion thresholds (e.g. what will become the query HMM for the next iteration), saving it to a file named <i>prefix</i><b>-</b><i>n</i><b>.sto</b> in Stockholm format, where <i>n</i> is the iteration number (from 1..N).  </dd> 
<dt><b>--acc</b></dt> 
<dd>Use accessions instead of names in the main output, where available for profiles and/or sequences.  </dd> 
<dt><b>--noali</b></dt> 
<dd>Omit the alignment section from the main output. This can greatly reduce the output volume.  </dd> 
<dt><b>--notextw</b></dt> 
<dd>Unlimit the length of each line in the main output. The default is a limit of 120 characters per line, which helps in displaying the output cleanly on terminals and in editors, but can truncate target profile description lines.  </dd> 
<dt><b>--textw</b><i> &lt;n&gt;</i></dt> 
<dd>Set the main output's line length limit to <i>&lt;n&gt;</i> characters per line. The default is 120.       </dd>
</dl> <h2>OPTIONS CONTROLLING SINGLE SEQUENCE SCORING (FIRST ITERATION)</h2>
<p>By default, the first iteration uses a search model constructed from a single query sequence. This model is constructed using a standard 20x20 substitution matrix for residue probabilities, and two additional parameters for position-independent gap open and gap extend probabilities. These options allow the default single-sequence scoring parameters to be changed.</p>

<dl> 
<dt><b>--popen</b><i> &lt;x&gt;</i></dt> 
<dd>Set the gap open probability for a single sequence query model to <i>&lt;x&gt;</i>. The default is 0.02. <i>&lt;x&gt;</i> must be &gt;= 0 and &lt; 0.5.  </dd> 
<dt><b>--pextend</b><i> &lt;x&gt;</i></dt> 
<dd>Set the gap extend probability for a single sequence query model to <i>&lt;x&gt;</i>. The default is 0.4. <i>&lt;x&gt;</i> must be &gt;= 0 and &lt; 1.0.  </dd> 
<dt><b>--mx</b><i> &lt;s&gt;</i></dt> 
<dd>Obtain residue alignment probabilities from the built-in substitution matrix named <i>&lt;s&gt;</i>. Several standard matrices are built-in, and do not need to be read from files. The matrix name <i>&lt;s&gt;</i> can be PAM30, PAM70, PAM120, PAM240, BLOSUM45, BLOSUM50, BLOSUM62, BLOSUM80, or BLOSUM90. Only one of the <b>--mx</b> and <b>--mxfile</b> options may be used.  </dd> 
<dt><b>--mxfile</b><i> mxfile</i></dt> 
<dd>Obtain residue alignment probabilities from the substitution matrix in file <i>mxfile</i>. The default score matrix is BLOSUM62 (this matrix is internal to HMMER and does not have to be available as a file). The format of a substitution matrix <i>mxfile</i> is the standard format accepted by BLAST, FASTA, and other sequence analysis software. See <b>ftp.ncbi.nlm.nih.gov/blast/matrices/</b> for example files. (The only exception: we require matrices to be square, so for DNA, use files like NCBI's NUC.4.4, not NUC.4.2.)   </dd>
</dl> <h2>OPTIONS CONTROLLING REPORTING THRESHOLDS</h2>
<p>Reporting thresholds control which hits are reported in output files (the main output, <b>--tblout</b>, and <b>--domtblout</b>). In each iteration, sequence hits and domain hits are ranked by statistical significance (E-value) and output is generated in two sections called per-target and per-domain output. In per-target output, by default, all sequence hits with an E-value &lt;= 10 are reported. In the per-domain output, for each target that has passed per-target reporting thresholds, all domains satisfying per-domain reporting thresholds are reported. By default, these are domains with conditional E-values of &lt;= 10. The following options allow you to change the default E-value reporting thresholds, or to use bit score thresholds instead.</p>

<dl> 
<dt><b>-E</b><i> &lt;x&gt;</i></dt> 
<dd>Report sequences with E-values &lt;= <i>&lt;x&gt;</i> in per-sequence output. The default is 10.0.  </dd> 
<dt><b>-T</b><i> &lt;x&gt;</i></dt> 
<dd>Use a bit score threshold for per-sequence output instead of an E-value threshold (any setting of <b>-E</b> is ignored). Report sequences with a bit score of &gt;= <i>&lt;x&gt;</i>. By default this option is unset.  </dd> 
<dt><b>-Z</b><i> &lt;x&gt;</i></dt> 
<dd>Declare the total size of the database to be <i>&lt;x&gt;</i> sequences, for purposes of E-value calculation. Normally E-values are calculated relative to the size of the database you actually searched (e.g. the number of sequences in <i>target_seqdb</i>). In some cases (for instance, if you've split your target sequence database into multiple files for parallelization of your search), you may know better what the actual size of your search space is.  </dd> 
<dt><b>--domE</b><i> &lt;x&gt;</i></dt> 
<dd>Report domains with conditional E-values &lt;= <i>&lt;x&gt;</i> in per-domain output, in addition to the top-scoring domain per significant sequence hit. The default is 10.0.  </dd> 
<dt><b>--domT</b><i> &lt;x&gt;</i></dt> 
<dd>Use a bit score threshold for per-domain output instead of an E-value threshold (any setting of <b>--domE</b> is ignored). Report domains with a bit score of &gt;= <i>&lt;x&gt;</i> in per-domain output, in addition to the top-scoring domain per significant sequence hit. By default this option is unset.  </dd> 
<dt><b>--domZ</b><i> &lt;x&gt;</i></dt> 
<dd>Declare the number of significant sequences to be <i>&lt;x&gt;</i> sequences, for purposes of conditional E-value calculation for additional domain significance. Normally conditional E-values are calculated relative to the number of sequences passing per-sequence reporting threshold.   </dd>
</dl> <h2>OPTIONS CONTROLLING INCLUSION THRESHOLDS</h2>
<p>Inclusion thresholds control which hits are included in the multiple alignment and profile constructed for the next search iteration. By default, a sequence must have a per-sequence E-value of &lt;= 0.001 (see <b>-E</b> option) to be included, and any additional domains in it besides the top-scoring one must have a conditional E-value of &lt;= 0.001 (see <b>--domE</b> option). The difference between reporting thresholds and inclusion thresholds is that inclusion thresholds control which hits actually get used in the next iteration (or the final output multiple alignment if the <b>-A</b> option is used), whereas reporting thresholds control what you see in output. Reporting thresholds are generally more loose so you can see borderline hits in the top of the noise that might be of interest.</p>

<dl> 
<dt><b>--incE</b><i> &lt;x&gt;</i></dt> 
<dd>Include sequences with E-values &lt;= <i>&lt;x&gt;</i> in subsequent iteration or final alignment output by <b>-A</b>. The default is 0.001.  </dd> 
<dt><b>--incT</b><i> &lt;x&gt;</i></dt> 
<dd>Use a bit score threshold for per-sequence inclusion instead of an E-value threshold (any setting of <b>--incE</b> is ignored). Include sequences with a bit score of &gt;= <i>&lt;x&gt;</i>. By default this option is unset.  </dd> 
<dt><b>--incdomE</b><i> &lt;x&gt;</i></dt> 
<dd>Include domains with conditional E-values &lt;= <i>&lt;x&gt;</i> in subsequent iteration or final alignment output by <b>-A</b>, in addition to the top-scoring domain per significant sequence hit. The default is 0.001.  </dd> 
<dt><b>--incdomT</b><i> &lt;x&gt;</i></dt> 
<dd>Use a bit score threshold for per-domain inclusion instead of an E-value threshold (any setting of <b>--incdomE</b> is ignored). Include domains with a bit score of &gt;= <i>&lt;x&gt;</i>. By default this option is unset.    </dd>
</dl> <h2>OPTIONS CONTROLLING ACCELERATION HEURISTICS</h2>
<p>HMMER3 searches are accelerated in a three-step filter pipeline: the MSV filter, the Viterbi filter, and the Forward filter. The first filter is the fastest and most approximate; the last is the full Forward scoring algorithm, slowest but most accurate. There is also a bias filter step between MSV and Viterbi. Targets that pass all the steps in the acceleration pipeline are then subjected to postprocessing -- domain identification and scoring using the Forward/Backward algorithm.</p>
<p>Essentially the only free parameters that control HMMER's heuristic filters are the P-value thresholds controlling the expected fraction of nonhomologous sequences that pass the filters. Setting the default thresholds higher will pass a higher proportion of nonhomologous sequence, increasing sensitivity at the expense of speed; conversely, setting lower P-value thresholds will pass a smaller proportion, decreasing sensitivity and increasing speed. Setting a filter's P-value threshold to 1.0 means it will passing all sequences, and effectively disables the filter.</p>
<p>Changing filter thresholds only removes or includes targets from consideration; changing filter thresholds does not alter bit scores, E-values, or alignments, all of which are determined solely in postprocessing.</p>

<dl> 
<dt><b>--max</b></dt> 
<dd>Maximum sensitivity. Turn off all filters, including the bias filter, and run full Forward/Backward postprocessing on every target. This increases sensitivity slightly, at a large cost in speed.  </dd> 
<dt><b>--F1</b><i> &lt;x&gt;</i></dt> 
<dd>First filter threshold; set the P-value threshold for the MSV filter step. The default is 0.02, meaning that roughly 2% of the highest scoring nonhomologous targets are expected to pass the filter.  </dd> 
<dt><b>--F2</b><i> &lt;x&gt;</i></dt> 
<dd>Second filter threshold; set the P-value threshold for the Viterbi filter step. The default is 0.001.  </dd> 
<dt><b>--F3</b><i> &lt;x&gt;</i></dt> 
<dd>Third filter threshold; set the P-value threshold for the Forward filter step. The default is 1e-5.  </dd> 
<dt><b>--nobias</b></dt> 
<dd>Turn off the bias filter. This increases sensitivity somewhat, but can come at a high cost in speed, especially if the query has biased residue composition (such as a repetitive sequence region, or if it is a membrane protein with large regions of hydrophobicity). Without the bias filter, too many sequences may pass the filter with biased queries, leading to slower than expected performance as the computationally intensive Forward/Backward algorithms shoulder an abnormally heavy load.    </dd>
</dl> <h2>OPTIONS CONTROLLING PROFILE CONSTRUCTION (LATER ITERATIONS)</h2>
<p><b>jackhmmer</b> always includes your original query sequence in the alignment result at every iteration, and consensus positions are always defined by that query sequence. That is, a <b>jackhmmer</b> profile is always the same length as your original query, at every iteration. Therefore <b>jackhmmer</b> gives you less control over profile construction than <b>hmmbuild</b> does; it does not have the <b>--fast</b>, or <b>--hand</b>, or <b>--symfrac</b> options. The only profile construction option available in <b>jackhmmer</b> is <b>--fragthresh</b>:</p>

<dl> 
<dt><b>--fragthresh</b><i> &lt;x&gt;</i></dt> 
<dd>We only want to count terminal gaps as deletions if the aligned sequence is known to be full-length, not if it is a fragment (for instance, because only part of it was sequenced). HMMER uses a simple rule to infer fragments: if the sequence length L is less than or equal to a fraction <i>&lt;x&gt;</i> times the alignment length in columns, then the sequence is handled as a fragment. The default is 0.5. Setting <b>--fragthresh 0</b> will define no (nonempty) sequence as a fragment; you might want to do this if you know you've got a carefully curated alignment of full-length sequences. Setting <b>--fragthresh 1</b> will define all sequences as fragments; you might want to do this if you know your alignment is entirely composed of fragments, such as translated short reads in metagenomic shotgun data.    </dd>
</dl> <h2>OPTIONS CONTROLLING RELATIVE WEIGHTS</h2>
<p>Whenever a profile is built from a multiple alignment, HMMER uses an ad hoc sequence weighting algorithm to downweight closely related sequences and upweight distantly related ones. This has the effect of making models less biased by uneven phylogenetic representation. For example, two identical sequences would typically each receive half the weight that one sequence would (and this is why <b>jackhmmer</b> isn't concerned about always including your original query sequence in each iteration's alignment, even if it finds it again in the database you're searching). These options control which algorithm gets used.</p>

<dl> 
<dt><b>--wpb</b></dt> 
<dd>Use the Henikoff position-based sequence weighting scheme [Henikoff and Henikoff, J. Mol. Biol. 243:574, 1994]. This is the default.  </dd> 
<dt><b>--wgsc</b></dt> 
<dd>Use the Gerstein/Sonnhammer/Chothia weighting algorithm [Gerstein et al, J. Mol. Biol. 235:1067, 1994].  </dd> 
<dt><b>--wblosum</b></dt> 
<dd>Use the same clustering scheme that was used to weight data in calculating BLOSUM substitution matrices [Henikoff and Henikoff, Proc. Natl. Acad. Sci 89:10915, 1992]. Sequences are single-linkage clustered at an identity threshold (default 0.62; see <b>--wid</b>) and within each cluster of c sequences, each sequence gets relative weight 1/c.  </dd> 
<dt><b>--wnone</b></dt> 
<dd>No relative weights. All sequences are assigned uniform weight.  </dd> 
<dt><b>--wid</b><i> &lt;x&gt;</i></dt> 
<dd>Sets the identity threshold used by single-linkage clustering when using <b>--wblosum</b>. Invalid with any other weighting scheme. Default is 0.62.      </dd>
</dl> <h2>OPTIONS CONTROLLING EFFECTIVE SEQUENCE NUMBER</h2>
<p>After relative weights are determined, they are normalized to sum to a total effective sequence number, <i>eff_nseq</i>. This number may be the actual number of sequences in the alignment, but it is almost always smaller than that. The default entropy weighting method (<b>--eent</b>) reduces the effective sequence number to reduce the information content (relative entropy, or average expected score on true homologs) per consensus position. The target relative entropy is controlled by a two-parameter function, where the two parameters are settable with <b>--ere</b> and <b>--esigma</b>.</p>

<dl> 
<dt><b>--eent</b></dt> 
<dd>Adjust effective sequence number to achieve a specific relative entropy per position (see <b>--ere</b>). This is the default.  </dd> 
<dt><b>--eclust</b></dt> 
<dd>Set effective sequence number to the number of single-linkage clusters at a specific identity threshold (see <b>--eid</b>). This option is not recommended; it's for experiments evaluating how much better <b>--eent</b> is.  </dd> 
<dt><b>--enone</b></dt> 
<dd>Turn off effective sequence number determination and just use the actual number of sequences. One reason you might want to do this is to try to maximize the relative entropy/position of your model, which may be useful for short models.  </dd> 
<dt><b>--eset</b><i> &lt;x&gt;</i></dt> 
<dd>Explicitly set the effective sequence number for all models to <i>&lt;x&gt;</i>.  </dd> 
<dt><b>--ere</b><i> &lt;x&gt;</i></dt> 
<dd>Set the minimum relative entropy/position target to <i>&lt;x&gt;</i>. Requires <b>--eent</b>. Default depends on the sequence alphabet; for protein sequences, it is 0.59 bits/position.  </dd> 
<dt><b>--esigma</b><i> &lt;x&gt;</i></dt> 
<dd>Sets the minimum relative entropy contributed by an entire model alignment, over its whole length. This has the effect of making short models have higher relative entropy per position than <b>--ere</b> alone would give. The default is 45.0 bits.  </dd> 
<dt><b>--eid</b><i> &lt;x&gt;</i></dt> 
<dd>Sets the fractional pairwise identity cutoff used by single linkage clustering with the <b>--eclust</b> option. The default is 0.62.    </dd>
</dl> <h2>OPTIONS CONTROLLING PRIORS</h2>
<p>In profile construction, by default, weighted counts are converted to mean posterior probability parameter estimates using mixture Dirichlet priors. Default mixture Dirichlet prior parameters for protein models and for nucleic acid (RNA and DNA) models are built in. The following options allow you to override the default priors.</p>

<dl> 
<dt><b>--pnone</b></dt> 
<dd>Don't use any priors. Probability parameters will simply be the observed frequencies, after relative sequence weighting.  </dd> 
<dt><b>--plaplace</b></dt> 
<dd>Use a Laplace +1 prior in place of the default mixture Dirichlet prior.    </dd>
</dl> <h2>OPTIONS CONTROLLING E-VALUE CALIBRATION</h2>
<p>Estimating the location parameters for the expected score distributions for MSV filter scores, Viterbi filter scores, and Forward scores requires three short random sequence simulations.</p>

<dl> 
<dt><b>--EmL</b><i> &lt;n&gt;</i></dt> 
<dd>Sets the sequence length in simulation that estimates the location parameter mu for MSV filter E-values. Default is 200.  </dd> 
<dt><b>--EmN</b><i> &lt;n&gt;</i></dt> 
<dd>Sets the number of sequences in simulation that estimates the location parameter mu for MSV filter E-values. Default is 200.  </dd> 
<dt><b>--EvL</b><i> &lt;n&gt;</i></dt> 
<dd>Sets the sequence length in simulation that estimates the location parameter mu for Viterbi filter E-values. Default is 200.  </dd> 
<dt><b>--EvN</b><i> &lt;n&gt;</i></dt> 
<dd>Sets the number of sequences in simulation that estimates the location parameter mu for Viterbi filter E-values. Default is 200.  </dd> 
<dt><b>--EfL</b><i> &lt;n&gt;</i></dt> 
<dd>Sets the sequence length in simulation that estimates the location parameter tau for Forward E-values. Default is 100.  </dd> 
<dt><b>--EfN</b><i> &lt;n&gt;</i></dt> 
<dd>Sets the number of sequences in simulation that estimates the location parameter tau for Forward E-values. Default is 200.  </dd> 
<dt><b>--Eft</b><i> &lt;x&gt;</i></dt> 
<dd>Sets the tail mass fraction to fit in the simulation that estimates the location parameter tau for Forward evalues. Default is 0.04.   </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>--nonull2</b></dt> 
<dd>Turn off the null2 score corrections for biased composition.  </dd> 
<dt><b>-Z</b><i> &lt;x&gt;</i></dt> 
<dd>Assert that the total number of targets in your searches is <i>&lt;x&gt;</i>, for the purposes of per-sequence E-value calculations, rather than the actual number of targets seen.  </dd> 
<dt><b>--domZ</b><i> &lt;x&gt;</i></dt> 
<dd>Assert that the total number of targets in your searches is <i>&lt;x&gt;</i>, for the purposes of per-domain conditional E-value calculations, rather than the number of targets that passed the reporting thresholds.  </dd> 
<dt><b>--seed</b><i> &lt;n&gt;</i></dt> 
<dd>Seed the random number generator with <i>&lt;n&gt;</i>, an integer &gt;= 0. If <i>&lt;n&gt;</i> is &gt;0, any stochastic simulations will be reproducible; the same command will give the same results. If <i>&lt;n&gt;</i> is 0, the random number generator is seeded arbitrarily, and stochastic simulations will vary from run to run of the same command. The default seed is 42.   </dd> 
<dt><b>--qformat</b><i> &lt;s&gt;</i></dt> 
<dd>Assert that input query <i>seqfile</i> is in format <i>&lt;s&gt;</i>, bypassing format autodetection. Common choices for <i>&lt;s&gt;</i> include: <b>fasta</b>, <b>embl</b>, <b>genbank.</b> Alignment formats also work; common choices include: <b>stockholm</b>, <b>a2m</b>, <b>afa</b>, <b>psiblast</b>, <b>clustal</b>, <b>phylip</b>. <b>jackhmmer</b> always uses a single sequence query to start its search, so when the input <i>seqfile</i> is an alignment, <b>jackhmmer</b> reads it one unaligned query sequence at a time, not as an alignment. For more information, and for codes for some less common formats, see main documentation. The string <i>&lt;s&gt;</i> is case-insensitive (<b>fasta</b> or <b>FASTA</b> both work).  </dd> 
<dt><b>--tformat</b><i> &lt;s&gt;</i></dt> 
<dd>Assert that the input target sequence <i>seqdb</i> is in format <i>&lt;s&gt;</i>. See <b>--qformat</b> above for accepted choices for <i>&lt;s&gt;</i>.    </dd> 
<dt><b>--cpu</b><i> &lt;n&gt;</i></dt> 
<dd>Set the number of parallel worker threads to <i>&lt;n&gt;</i>. On multicore machines, the default is 2. You can also control this number by setting an environment variable, <i>HMMER_NCPU</i>. There is also a master thread, so the actual number of threads that HMMER spawns is <i>&lt;n&gt;</i>+1. <p>This option is not available if HMMER was compiled with POSIX threads support turned off.</p>    </dd> 
<dt><b>--stall</b></dt> 
<dd>For debugging the MPI master/worker version: pause after start, to enable the developer to attach debuggers to the running master and worker(s) processes. Send SIGCONT signal to release the pause. (Under gdb: <b>(gdb) signal SIGCONT</b>) (Only available if optional MPI support was enabled at compile-time.)  </dd> 
<dt><b>--mpi</b></dt> 
<dd>Run under MPI control with master/worker parallelization (using <b>mpirun</b>, for example, or equivalent). Only available if optional MPI support was enabled at compile-time.      </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
