---
title: "hmmbuild(1)"
name: "hmmbuild"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmmbuild/"
description: "hmmbuild – construct profiles from multiple sequence alignments"
---

<p>hmmbuild – construct profiles from multiple sequence alignments</p>
 <h2>SYNOPSIS</h2>
<pre><code>hmmbuild [options] hmmfile msafile</code></pre><h2>DESCRIPTION</h2>
<p>For each multiple sequence alignment in <i>msafile</i> build a profile HMM and save it to a new file <i>hmmfile</i>.</p>

<p><i>msafile</i> may be '-' (dash), which means reading this input from stdin rather than a file.</p>

<p><i>hmmfile</i> may not be '-' (stdout), because sending the HMM file to stdout would conflict with the other text output of the program.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.  </dd> 
<dt><b>-n</b><i> &lt;s&gt;</i></dt> 
<dd>Name the new profile <i>&lt;s&gt;</i>. The default is to use the name of the alignment (if one is present in the <i>msafile</i>, or, failing that, the name of the <i>hmmfile</i>. If <i>msafile</i> contains more than one alignment, <b>-n</b> doesn't work, and every alignment must have a name annotated in the <i>msafile</i> (as in Stockholm #=GF ID annotation).   </dd> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Direct the summary output to file <i>&lt;f&gt;</i>, rather than to stdout.  </dd> 
<dt><b>-O</b><i> &lt;f&gt;</i></dt> 
<dd>After each model is constructed, resave annotated, possibly modified source alignments to a file <i>&lt;f&gt;</i> in Stockholm format. The alignments are annotated with a reference annotation line indicating which columns were assigned as consensus, and sequences are annotated with what relative sequence weights were assigned. Some residues of the alignment may have been shifted to accommodate restrictions of the Plan7 profile architecture, which disallows transitions between insert and delete states.   </dd>
</dl> <h2>OPTIONS FOR SPECIFYING THE ALPHABET</h2>
<dl> 
<dt><b>--amino</b></dt> 
<dd>Assert that sequences in <i>msafile</i> are protein, bypassing alphabet autodetection.  </dd> 
<dt><b>--dna</b></dt> 
<dd>Assert that sequences in <i>msafile</i> are DNA, bypassing alphabet autodetection.  </dd> 
<dt><b>--rna</b></dt> 
<dd>Assert that sequences in <i>msafile</i> are RNA, bypassing alphabet autodetection.  </dd>
</dl> <h2>OPTIONS CONTROLLING PROFILE CONSTRUCTION</h2>
<p>These options control how consensus columns are defined in an alignment.</p>

<dl> 
<dt><b>--fast</b></dt> 
<dd>Define consensus columns as those that have a fraction &gt;= <b>symfrac</b> of residues as opposed to gaps. (See below for the <b>--symfrac</b> option.) This is the default.  </dd> 
<dt><b>--hand</b></dt> 
<dd>Define consensus columns in next profile using reference annotation to the multiple alignment. This allows you to define any consensus columns you like.  </dd> 
<dt><b>--symfrac</b><i> &lt;x&gt;</i></dt> 
<dd>Define the residue fraction threshold necessary to define a consensus column when using the <b>--fast</b> option. The default is 0.5. The symbol fraction in each column is calculated after taking relative sequence weighting into account, and ignoring gap characters corresponding to ends of sequence fragments (as opposed to internal insertions/deletions). Setting this to 0.0 means that every alignment column will be assigned as consensus, which may be useful in some cases. Setting it to 1.0 means that only columns that include 0 gaps (internal insertions/deletions) will be assigned as consensus.  </dd> 
<dt><b>--fragthresh</b><i> &lt;x&gt;</i></dt> 
<dd>We only want to count terminal gaps as deletions if the aligned sequence is known to be full-length, not if it is a fragment (for instance, because only part of it was sequenced). HMMER uses a simple rule to infer fragments: if the range of a sequence in the alignment (the number of alignment columns between the first and last positions of the sequence) is less than or equal to a fraction <i>&lt;x&gt;</i> times the alignment length in columns, then the sequence is handled as a fragment. The default is 0.5. Setting <b>--fragthresh 0</b> will define no (nonempty) sequence as a fragment; you might want to do this if you know you've got a carefully curated alignment of full-length sequences. Setting <b>--fragthresh 1</b> will define all sequences as fragments; you might want to do this if you know your alignment is entirely composed of fragments, such as translated short reads in metagenomic shotgun data.   </dd>
</dl> <h2>OPTIONS CONTROLLING RELATIVE WEIGHTS</h2>
<p>HMMER uses an ad hoc sequence weighting algorithm to downweight closely related sequences and upweight distantly related ones. This has the effect of making models less biased by uneven phylogenetic representation. For example, two identical sequences would typically each receive half the weight that one sequence would. These options control which algorithm gets used.</p>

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
<dd>Sets the identity threshold used by single-linkage clustering when using <b>--wblosum</b>. Invalid with any other weighting scheme. Default is 0.62.     </dd>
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
<dd>Set the minimum relative entropy/position target to <i>&lt;x&gt;</i>. Requires <b>--eent</b>. Default depends on the sequence alphabet. For protein sequences, it is 0.59 bits/position; for nucleotide sequences, it is 0.45 bits/position.  </dd> 
<dt><b>--esigma</b><i> &lt;x&gt;</i></dt> 
<dd>Sets the minimum relative entropy contributed by an entire model alignment, over its whole length. This has the effect of making short models have higher relative entropy per position than <b>--ere</b> alone would give. The default is 45.0 bits.  </dd> 
<dt><b>--eid</b><i> &lt;x&gt;</i></dt> 
<dd>Sets the fractional pairwise identity cutoff used by single linkage clustering with the <b>--eclust</b> option. The default is 0.62.   </dd>
</dl> <h2>OPTIONS CONTROLLING PRIORS</h2>
<p>By default, weighted counts are converted to mean posterior probability parameter estimates using mixture Dirichlet priors. Default mixture Dirichlet prior parameters for protein models and for nucleic acid (RNA and DNA) models are built in. The following options allow you to override the default priors.</p>

<dl> 
<dt><b>--pnone</b></dt> 
<dd>Don't use any priors. Probability parameters will simply be the observed frequencies, after relative sequence weighting.  </dd> 
<dt><b>--plaplace</b></dt> 
<dd>Use a Laplace +1 prior in place of the default mixture Dirichlet prior.     </dd>
</dl> <h2>OPTIONS CONTROLLING SINGLE SEQUENCE SCORING</h2>
<p>By default, if a query is a single sequence from a file in <i>fasta</i> format, <b>hmmbuild</b> constructs a search model from that sequence and a standard 20x20 substitution matrix for residue probabilities, along with two additional parameters for position-independent gap open and gap extend probabilities. These options allow the default single-sequence scoring parameters to be changed, and for single-sequence scoring options to be applied to a single sequence coming from an aligned format.</p>

<dl> 
<dt><b>--singlemx</b></dt> 
<dd>If a single sequence query comes from a multiple sequence alignment file, such as in <i>stockholm</i> format, the search model is by default constructed as is typically done for multiple sequence alignments. This option forces <b>hmmbuild</b> to use the single-sequence method with substitution score matrix.  </dd> 
<dt><b>--mx</b><i> &lt;s&gt;</i></dt> 
<dd>Obtain residue alignment probabilities from the built-in substitution matrix named <i>&lt;s&gt;</i>. Several standard matrices are built-in, and do not need to be read from files. The matrix name <i>&lt;s&gt;</i> can be PAM30, PAM70, PAM120, PAM240, BLOSUM45, BLOSUM50, BLOSUM62, BLOSUM80, BLOSUM90, or DNA1. Only one of the <b>--mx</b> and <b>--mxfile</b> options may be used.  </dd> 
<dt><b>--mxfile</b><i> &lt;mxfile&gt;</i></dt> 
<dd>Obtain residue alignment probabilities from the substitution matrix in file <i>&lt;mxfile&gt;</i>. The default score matrix is BLOSUM62 for protein sequences, and DNA1 for nucleotide sequences (these matrices are internal to HMMER and do not need to be available as a file). The format of a substitution matrix <i>&lt;mxfile&gt;</i> is the standard format accepted by BLAST, FASTA, and other sequence analysis software. See ftp.ncbi.nlm.nih.gov/blast/matrices/ for example files. (The only exception: we require matrices to be square, so for DNA, use files like NCBI's NUC.4.4, not NUC.4.2.)  </dd> 
<dt><b>--popen</b><i> &lt;x&gt;</i></dt> 
<dd>Set the gap open probability for a single sequence query model to <i>&lt;x&gt;</i>. The default is 0.02. <i>&lt;x&gt;</i> must be &gt;= 0 and &lt; 0.5.  </dd> 
<dt><b>--pextend</b><i> &lt;x&gt;</i></dt> 
<dd>Set the gap extend probability for a single sequence query model to <i>&lt;x&gt;</i>. The default is 0.4. <i>&lt;x&gt;</i> must be &gt;= 0 and &lt; 1.0.   </dd>
</dl> <h2>OPTIONS CONTROLLING E-VALUE CALIBRATION</h2>
<p>The location parameters for the expected score distributions for MSV filter scores, Viterbi filter scores, and Forward scores require three short random sequence simulations.</p>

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
<dt><b>--cpu</b><i> &lt;n&gt;</i></dt> 
<dd>Set the number of parallel worker threads to <i>&lt;n&gt;</i>. On multicore machines, the default is 2. You can also control this number by setting an environment variable, <i>HMMER_NCPU</i>. There is also a master thread, so the actual number of threads that HMMER spawns is <i>&lt;n&gt;</i>+1. <p>This option is not available if HMMER was compiled with POSIX threads support turned off.</p>    </dd> 
<dt><b>--informat</b><i> &lt;s&gt;</i></dt> 
<dd>Assert that input <i>msafile</i> is in alignment format <i>&lt;s&gt;</i>, bypassing format autodetection. Common choices for <i>&lt;s&gt;</i> include: <b>stockholm</b>, <b>a2m</b>, <b>afa</b>, <b>psiblast</b>, <b>clustal</b>, <b>phylip</b>. For more information, and for codes for some less common formats, see main documentation. The string <i>&lt;s&gt;</i> is case-insensitive (<b>a2m</b> or <b>A2M</b> both work).   </dd> 
<dt><b>--seed</b><i> &lt;n&gt;</i></dt> 
<dd>Seed the random number generator with <i>&lt;n&gt;</i>, an integer &gt;= 0. If <i>&lt;n&gt;</i> is nonzero, any stochastic simulations will be reproducible; the same command will give the same results. If <i>&lt;n&gt;</i> is 0, the random number generator is seeded arbitrarily, and stochastic simulations will vary from run to run of the same command. The default seed is 42.   </dd> 
<dt><b>--w_beta</b><i> &lt;x&gt;</i></dt> 
<dd>Window length tail mass. The upper bound, <i>W</i>, on the length at which nhmmer expects to find an instance of the model is set such that the fraction of all sequences generated by the model with length <i>&gt;= W</i> is less than <i>&lt;x&gt;</i>. The default is 1e-7.    </dd> 
<dt><b>--w_length</b><i> &lt;n&gt;</i></dt> 
<dd>Override the model instance length upper bound, <i>W</i>, which is otherwise controlled by <b>--w_beta</b>. It should be larger than the model length. The value of <i>W</i> is used deep in the acceleration pipeline, and modest changes are not expected to impact results (though larger values of <i>W</i> do lead to longer run time).   </dd> 
<dt><b>--mpi</b></dt> 
<dd>Run as a parallel MPI program. Each alignment is assigned to a MPI worker node for construction. (Therefore, the maximum parallelization cannot exceed the number of alignments in the input <i>msafile</i>.) This is useful when building large profile libraries. This option is only available if optional MPI capability was enabled at compile-time.   </dd> 
<dt><b>--stall</b></dt> 
<dd>For debugging MPI parallelization: arrest program execution immediately after start, and wait for a debugger to attach to the running process and release the arrest.   </dd> 
<dt><b>--maxinsertlen</b><i> &lt;n&gt;</i></dt> 
<dd>Restrict insert length parameterization such that the expected insert length at each position of the model is no more than <i>&lt;n&gt;</i>.     </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
