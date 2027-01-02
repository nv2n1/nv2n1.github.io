---
title: "nhmmer(1)"
name: "nhmmer"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nhmmer/"
description: "nhmmer – search DNA queries against a DNA sequence database"
---

<p>nhmmer – search DNA queries against a DNA sequence database</p>

 <h2>SYNOPSIS</h2>
<pre><code>nhmmer [options] queryfile seqdb</code></pre><h2>DESCRIPTION</h2>
<p><b>nhmmer</b> is used to search one or more nucleotide queries against a nucleotide sequence database. For each query in <i>queryfile</i>, use that query to search the target database of sequences in <i>seqdb</i>, and output a ranked list of the hits with the most significant matches to the query. A query may be either a profile model built using <b>hmmbuild</b>, a sequence alignment, or a single sequence. Sequence based queries can be in a number of formats (see <b>--qformat</b>), and can typically be autodetected. Note that only Stockholm format supports queries made up of more than one sequence alignment.</p>

<p>Either the query <i>queryfile</i> or the target <i>seqdb</i> may be '-' (a dash character), in which case the query file or target database input will be read from a &lt;stdin&gt; pipe instead of from a file. Only one input source can come through &lt;stdin&gt;, not both. If the <i>queryfile</i> contains more than one query, then <i>seqdb</i> cannot come from stdin, because we can't rewind the streaming target database to search it with another profile.</p>

<p>If the query is sequence-based (unaligned or aligned), a new file containing the HMM(s) built from the input(s) in <i>queryfile</i> may optionally be produced, with the filename set using the <b>--hmmout</b> flag.</p>

<p>The output format is designed to be human-readable, but is often so voluminous that reading it is impractical, and parsing it is a pain. The <b>--tblout</b> option saves output in a simple tabular format that is concise and easier to parse. The <b>-o</b> option allows redirecting the main output, including throwing it away in /dev/null.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.    </dd>
</dl> <h2>OPTIONS FOR CONTROLLING OUTPUT</h2>
<dl> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Direct the main human-readable output to a file <i>&lt;f&gt;</i> instead of the default stdout.  </dd> 
<dt><b>-A</b><i> &lt;f&gt;</i></dt> 
<dd>Save a multiple alignment of all significant hits (those satisfying &quot;inclusion thresholds&quot;) to the file <i>&lt;f&gt;</i>.  </dd> 
<dt><b>--tblout</b><i> &lt;f&gt;</i></dt> 
<dd>Save a simple tabular (space-delimited) file summarizing the per-target output, with one data line per homologous target sequence found.  </dd> 
<dt><b>--dfamtblout</b><i> &lt;f&gt;</i></dt> 
<dd>Save a tabular (space-delimited) file summarizing the per-hit output, similar to <b>--tblout</b> but more succinct.  </dd> 
<dt><b>--aliscoresout</b><i> &lt;f&gt;</i></dt> 
<dd>Save to file a list of per-position scores for each hit. This is useful, for example, in identifying regions of high score density for use in resolving overlapping hits from different models.  </dd> 
<dt><b>--hmmout</b><i> &lt;f&gt;</i></dt> 
<dd>If <i>queryfile</i> is sequence-based, write the internally-computed HMM(s) to file <i>&lt;f&gt;</i>.   </dd> 
<dt><b>--acc</b></dt> 
<dd>Use accessions instead of names in the main output, where available for profiles and/or sequences.  </dd> 
<dt><b>--noali</b></dt> 
<dd>Omit the alignment section from the main output. This can greatly reduce the output volume.  </dd> 
<dt><b>--notextw</b></dt> 
<dd>Unlimit the length of each line in the main output. The default is a limit of 120 characters per line, which helps in displaying the output cleanly on terminals and in editors, but can truncate target profile description lines.  </dd> 
<dt><b>--textw</b><i> &lt;n&gt;</i></dt> 
<dd>Set the main output's line length limit to <i>&lt;n&gt;</i> characters per line. The default is 120.    </dd>
</dl> <h2>OPTIONS CONTROLLING SINGLE SEQUENCE SCORING</h2>
<p>By default, if a query is a single sequence from a file in fasta format, <b>nhmmer</b> uses a search model constructed from that sequence and a standard 20x20 substitution matrix for residue probabilities, along with two additional parameters for position-independent gap open and gap extend probabilities. These options allow the default single-sequence scoring parameters to be changed, and for single-sequence scoring options to be applied to a single sequence coming from an aligned format.</p>

<dl> 
<dt><b>--singlemx</b></dt> 
<dd>If a single sequence query comes from a multiple sequence alignment file, such as in Stockholm format, the search model is by default constructed as is typically done for multiple sequence alignments. This option forces <b>nhmmer</b> to use the single-sequence method with substitution score matrix.  </dd> 
<dt><b>--mxfile</b><i>&lt;mxfile</i></dt> 
<dd>Obtain residue alignment probabilities from the substitution matrix in file <i>mxfile</i>. The default score matrix is DNA1 (this matrix is internal to HMMER and does not have to be available as a file). The format of a substitution matrix <i>mxfile</i> is the standard format accepted by BLAST, FASTA, and other sequence analysis software. See <b>ftp.ncbi.nlm.nih.gov/blast/matrices/</b> for example files. (The only exception: we require matrices to be square, so for DNA, use files like NCBI's NUC.4.4, not NUC.4.2.)   </dd> 
<dt><b>--popen</b><i> &lt;x&gt;</i></dt> 
<dd>Set the gap open probability for a single sequence query model to <i>&lt;x&gt;</i>. The default is 0.02. <i>&lt;x&gt;</i> must be &gt;= 0 and &lt; 0.5.  </dd> 
<dt><b>--pextend</b><i> &lt;x&gt;</i></dt> 
<dd>Set the gap extend probability for a single sequence query model to <i>&lt;x&gt;</i>. The default is 0.4. <i>&lt;x&gt;</i> must be &gt;= 0 and &lt; 1.0.    </dd>
</dl> <h2>OPTIONS CONTROLLING REPORTING THRESHOLDS</h2>
<p>Reporting thresholds control which hits are reported in output files (the main output, <b>--tblout</b>, and <b>--dfamtblout</b>). Hits are ranked by statistical significance (E-value).</p>

<dl> 
<dt><b>-E</b><i> &lt;x&gt;</i></dt> 
<dd>Report target sequences with an E-value of &lt;= <i>&lt;x&gt;</i>. The default is 10.0, meaning that on average, about 10 false positives will be reported per query, so you can see the top of the noise and decide for yourself if it's really noise.  </dd> 
<dt><b>-T</b><i> &lt;x&gt;</i></dt> 
<dd>Instead of thresholding output on E-value, instead report target sequences with a bit score of &gt;= <i>&lt;x&gt;</i>.     </dd>
</dl> <h2>OPTIONS FOR INCLUSION THRESHOLDS</h2>
<p>Inclusion thresholds are stricter than reporting thresholds. Inclusion thresholds control which hits are considered to be reliable enough to be included in an output alignment or a subsequent search round, or marked as significant (&quot;!&quot;) as opposed to questionable (&quot;?&quot;) in hit output.</p>

<dl> 
<dt><b>--incE</b><i> &lt;x&gt;</i></dt> 
<dd>Use an E-value of &lt;= <i>&lt;x&gt;</i> as the inclusion threshold. The default is 0.01, meaning that on average, about 1 false positive would be expected in every 100 searches with different query sequences.  </dd> 
<dt><b>--incT</b><i> &lt;x&gt;</i></dt> 
<dd>Instead of using E-values for setting the inclusion threshold, use a bit score of &gt;= <i>&lt;x&gt;</i> as the inclusion threshold. By default this option is unset.    </dd>
</dl> <h2>OPTIONS FOR MODEL-SPECIFIC SCORE THRESHOLDING</h2>
<p>Curated profile databases may define specific bit score thresholds for each profile, superseding any thresholding based on statistical significance alone.</p>
<p>To use these options, the profile must contain the appropriate (GA, TC, and/or NC) optional score threshold annotation; this is picked up by <b>hmmbuild</b> from Stockholm format alignment files. For a nucleotide model, each thresholding option has a single per-hit threshold &lt;x&gt; This acts as if <b>-T</b><i> &lt;x&gt;</i> <b>--incT</b><i> &lt;x&gt;</i> has been applied specifically using each model's curated thresholds.</p>

<dl> 
<dt><b>--cut_ga</b></dt> 
<dd>Use the GA (gathering) bit score threshold in the model to set per-hit reporting and inclusion thresholds. GA thresholds are generally considered to be the reliable curated thresholds defining family membership; for example, in Dfam, these thresholds are applied when annotating a genome with a model of a family known to be found in that organism. They may allow for minimal expected false discovery rate.  </dd> 
<dt><b>--cut_nc</b></dt> 
<dd>Use the NC (noise cutoff) bit score threshold in the model to set per-hit reporting and inclusion thresholds. NC thresholds are less stringent than GA; in the context of Pfam, they are generally used to store the score of the highest-scoring known false positive.  </dd> 
<dt><b>--cut_tc</b></dt> 
<dd>Use the TC (trusted cutoff) bit score threshold in the model to set per-hit reporting and inclusion thresholds. TC thresholds are more stringent than GA, and are generally considered to be the score of the lowest-scoring known true positive that is above all known false positives; for example, in Dfam, these thresholds are applied when annotating a genome with a model of a family not known to be found in that organism.     </dd>
</dl> <h2>OPTIONS CONTROLLING THE ACCELERATION PIPELINE</h2>
<p>HMMER3 searches are accelerated in a three-step filter pipeline: the scanning-SSV filter, the Viterbi filter, and the Forward filter. The first filter is the fastest and most approximate; the last is the full Forward scoring algorithm. There is also a bias filter step between SSV and Viterbi. Targets that pass all the steps in the acceleration pipeline are then subjected to postprocessing -- domain identification and scoring using the Forward/Backward algorithm.</p>
<p>Changing filter thresholds only removes or includes targets from consideration; changing filter thresholds does not alter bit scores, E-values, or alignments, all of which are determined solely in postprocessing.</p>

<dl> 
<dt><b>--max</b></dt> 
<dd>Turn off (nearly) all filters, including the bias filter, and run full Forward/Backward postprocessing on most of the target sequence. In contrast to <b>phmmer</b> and <b>hmmsearch</b>, where this flag really does turn off the filters entirely, the <b>--max</b> flag in <b>nhmmer</b> sets the scanning-SSV filter threshold to 0.4, not 1.0. Use of this flag increases sensitivity somewhat, at a large cost in speed.  </dd> 
<dt><b>--F1</b><i> &lt;x&gt;</i></dt> 
<dd>Set the P-value threshold for the SSV filter step. The default is 0.02, meaning that roughly 2% of the highest scoring nonhomologous targets are expected to pass the filter.  </dd> 
<dt><b>--F2</b><i> &lt;x&gt;</i></dt> 
<dd>Set the P-value threshold for the Viterbi filter step. The default is 0.001.  </dd> 
<dt><b>--F3</b><i> &lt;x&gt;</i></dt> 
<dd>Set the P-value threshold for the Forward filter step. The default is 1e-5.  </dd> 
<dt><b>--nobias</b></dt> 
<dd>Turn off the bias filter. This increases sensitivity somewhat, but can come at a high cost in speed, especially if the query has biased residue composition (such as a repetitive sequence region, or if it is a membrane protein with large regions of hydrophobicity). Without the bias filter, too many sequences may pass the filter with biased queries, leading to slower than expected performance as the computationally intensive Forward/Backward algorithms shoulder an abnormally heavy load.    </dd>
</dl> <h2>OPTIONS FOR SPECIFYING THE ALPHABET</h2>
<dl> 
<dt><b>--dna</b></dt> 
<dd>Assert that sequences in <i>msafile</i> are DNA, bypassing alphabet autodetection.  </dd> 
<dt><b>--rna</b></dt> 
<dd>Assert that sequences in <i>msafile</i> are RNA, bypassing alphabet autodetection.    </dd>
</dl> <h2>OPTIONS CONTROLLING SEED SEARCH HEURISTIC</h2>
<p>When searching with <b>nhmmer</b>, one may optionally precompute a binary version of the target database, using <b>makehmmerdb</b>, then search against that database. Using default settings, this yields a roughly 10-fold acceleration with small loss of sensitivity on benchmarks. This is achieved using a heuristic method that searches for seeds (ungapped alignments) around which full processing is done. This is essentially a replacement to the SSV stage. (This method has been extensively tested, but should still be treated as somewhat experimental.) The following options only impact <b>nhmmer</b> if the value of <b>--tformat</b> is <b>hmmerdb</b>.</p>
<p>Changing parameters for this seed-finding step will impact both speed and sensitivity - typically faster search leads to lower sensitivity.</p>

<dl> 
<dt><b>--seed_max_depth</b><i> &lt;n&gt;</i></dt> 
<dd>The seed step requires that a seed reach a specified bit score in length no longer than <i>&lt;n&gt;</i>. By default, this value is 15. Longer seeds allow a greater chance of meeting the bit score threshold, leading to diminished filtering (greater sensitivity, slower run time).  </dd> 
<dt><b>--seed_sc_thresh</b><i> &lt;x&gt;</i></dt> 
<dd>The seed must reach score <i>&lt;x&gt;</i> (in bits). The default is 15.0 bits. A higher threshold increases filtering stringency, leading to faster run times and lower sensitivity.  </dd> 
<dt><b>--seed_sc_density</b><i> &lt;x&gt;</i></dt> 
<dd>Either all prefixes or all suffixes of a seed must have bit density (bits per aligned position) of at least <i>&lt;x&gt;</i>. The default is 0.8 bits/position. An increase in the density requirement leads to increased filtering stringency, thus faster run times and lower sensitivity.  </dd> 
<dt><b>--seed_drop_max_len</b><i> &lt;n&gt;</i></dt> 
<dd>A seed may not have a run of length <i>&lt;n&gt;</i> in which the score drops by <b>--seed_drop_lim</b> or more. Basically, this prunes seeds that go through long slightly-negative seed extensions. The default is 4. Increasing the limit causes (slightly) diminished filtering efficiency, thus slower run times and higher sensitivity. (minor tuning option)  </dd> 
<dt><b>--seed_drop_lim</b><i> &lt;x&gt;</i></dt> 
<dd>In a seed, there may be no run of length <b>--seed_drop_max_len</b> in which the score drops by <b>--seed_drop_lim</b>. The default is 0.3 bits. Larger numbers mean less filtering. (minor tuning option)  </dd> 
<dt><b>--seed_req_pos</b><i> &lt;n&gt;</i></dt> 
<dd>A seed must contain a run of at least <i>&lt;n&gt;</i> positive-scoring matches. The default is 5. Larger values mean increased filtering. (minor tuning option)  </dd> 
<dt><b>--seed_ssv_length</b><i> &lt;n&gt;</i></dt> 
<dd>After finding a short seed, an ungapped alignment is extended in both directions in an attempt to meet the <b>--F1</b> score threshold. The window through which this ungapped alignment extends is length <i>&lt;n&gt;</i>. The default is 70. Decreasing this value slightly reduces run time, at a small risk of reduced sensitivity. (minor tuning option)   </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>--qformat</b><i> &lt;s&gt;</i></dt> 
<dd>Assert that input <i>queryfile</i> is a sequence file (unaligned or aligned), in format <i>&lt;s&gt;</i>, bypassing format autodetection. Common choices for <i>&lt;s&gt;</i> include: <b>fasta</b>, <b>embl</b>, <b>genbank.</b> Alignment formats also work, and will serve as the basis for automatic creation of a profile HMM used for searching; common choices include: <b>stockholm</b>, <b>a2m</b>, <b>afa</b>, <b>psiblast</b>, <b>clustal</b>, <b>phylip</b>. For more information, and for codes for some less common formats, see main documentation.   </dd> 
<dt><b>--qsingle_seqs</b></dt> 
<dd>Force <i>queryfile</i> to be read as individual sequences, even if it is in an msa format. For example, if the input is in aligned <b>stockholm</b> format, the <b>--qsingle_seqs</b> <br/> flag will cause each sequence in that alignment to be used as a separate query sequence.  </dd> 
<dt><b>--tformat</b><i> &lt;s&gt;</i></dt> 
<dd>Assert that target sequence database <i>seqdb</i> is in format <i>&lt;s&gt;</i>, bypassing format autodetection. Common choices for <i>&lt;s&gt;</i> include: <b>fasta</b>, <b>embl</b>, <b>genbank</b>, <b>fmindex</b>. Alignment formats also work; common choices include: <b>stockholm</b>, <b>a2m</b>, <b>afa</b>, <b>psiblast</b>, <b>clustal</b>, <b>phylip</b>. For more information, and for codes for some less common formats, see main documentation. The string <i>&lt;s&gt;</i> is case-insensitive (<b>fasta</b> or <b>FASTA</b> both work). The format <b>fmindex</b> indicates that the database file is a binary file produced using <b>makehmmerdb</b>.   </dd> 
<dt><b>--nonull2</b></dt> 
<dd>Turn off the null2 score corrections for biased composition.  </dd> 
<dt><b>-Z</b><i> &lt;x&gt;</i></dt> 
<dd>For the purposes of per-hit E-value calculations, Assert that the total size of the target database is <i>&lt;x&gt;</i> million nucleotides, rather than the actual number of targets seen.   </dd> 
<dt><b>--seed</b><i> &lt;n&gt;</i></dt> 
<dd>Set the random number seed to <i>&lt;n&gt;</i>. Some steps in postprocessing require Monte Carlo simulation. The default is to use a fixed seed (42), so that results are exactly reproducible. Any other positive integer will give different (but also reproducible) results. A choice of 0 uses a randomly chosen seed.   </dd> 
<dt><b>--w_beta</b><i> &lt;x&gt;</i></dt> 
<dd>Window length tail mass. The upper bound, <i>W</i>, on the length at which nhmmer expects to find an instance of the model is set such that the fraction of all sequences generated by the model with length &gt;= W is less than <i>&lt;x&gt;</i>. The default is 1e-7. This flag may be used to override the value of <i>W</i> established for the model by <b>hmmbuild</b>, or when the query is sequence-based.    </dd> 
<dt><b>--w_length</b><i> &lt;n&gt;</i></dt> 
<dd>Override the model instance length upper bound, W, which is otherwise controlled by <b>--w_beta</b>. It should be larger than the model length. The value of W is used deep in the acceleration pipeline, and modest changes are not expected to impact results (though larger values of W do lead to longer run time). This flag may be used to override the value of W established for the model by <b>hmmbuild</b>, or when the query is sequence-based.    </dd> 
<dt><b>--watson</b></dt> 
<dd>Only search the top strand. By default both the query sequence and its reverse-complement are searched.  </dd> 
<dt><b>--crick</b></dt> 
<dd>Only search the bottom (reverse-complement) strand. By default both the query sequence and its reverse-complement are searched.   </dd> 
<dt><b>--cpu</b><i> &lt;n&gt;</i></dt> 
<dd>Set the number of parallel worker threads to <i>&lt;n&gt;</i>. On multicore machines, the default is 2. You can also control this number by setting an environment variable, <i>HMMER_NCPU</i>. There is also a master thread, so the actual number of threads that HMMER spawns is <i>&lt;n&gt;</i>+1. <p>This option is not available if HMMER was compiled with POSIX threads support turned off.</p>     </dd> 
<dt><b>--stall</b></dt> 
<dd>For debugging the MPI master/worker version: pause after start, to enable the developer to attach debuggers to the running master and worker(s) processes. Send SIGCONT signal to release the pause. (Under gdb: <b>(gdb) signal SIGCONT</b>) (Only available if optional MPI support was enabled at compile-time.)  </dd> 
<dt><b>--mpi</b></dt> 
<dd>Run under MPI control with master/worker parallelization (using <b>mpirun</b>, for example, or equivalent). Only available if optional MPI support was enabled at compile-time.       </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
