---
title: "phmmer(1)"
name: "phmmer"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phmmer/"
description: "phmmer – search protein sequence(s) against a protein sequence database"
---

<p>phmmer – search protein sequence(s) against a protein sequence database</p>

 <h2>SYNOPSIS</h2>
<pre><code>phmmer [options] seqfile seqdb</code></pre><h2>DESCRIPTION</h2>
<p><b>phmmer</b> is used to search one or more query protein sequences against a protein sequence database. For each query sequence in <i>seqfile</i>, use that sequence to search the target database of sequences in <i>seqdb</i>, and output ranked lists of the sequences with the most significant matches to the query.</p>

<p>Either the query <i>seqfile</i> or the target <i>seqdb</i> may be '-' (a dash character), in which case the query sequences or target database input will be read from a &lt;stdin&gt; pipe instead of from a file. Only one input source can come through &lt;stdin&gt;, not both. An exception is that if the <i>seqfile</i> contains more than one query sequence, then <i>seqdb</i> cannot come from &lt;stdin&gt;, because we can't rewind the streaming target database to search it with another query.</p>

<p>The output format is designed to be human-readable, but is often so voluminous that reading it is impractical, and parsing it is a pain. The <b>--tblout</b> and <b>--domtblout</b> options save output in simple tabular formats that are concise and easier to parse. The <b>-o</b> option allows redirecting the main output, including throwing it away in /dev/null.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.   </dd>
</dl> <h2>OPTIONS FOR CONTROLLING OUTPUT</h2>
<dl> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Direct the main human-readable output to a file <i>&lt;f&gt;</i> instead of the default stdout.  </dd> 
<dt><b>-A</b><i> &lt;f&gt;</i></dt> 
<dd>Save a multiple alignment of all significant hits (those satisfying inclusion thresholds) to the file <i>&lt;f&gt;</i> in Stockholm format.  </dd> 
<dt><b>--tblout</b><i> &lt;f&gt;</i></dt> 
<dd>Save a simple tabular (space-delimited) file summarizing the per-target output, with one data line per homologous target sequence found.  </dd> 
<dt><b>--domtblout</b><i> &lt;f&gt;</i></dt> 
<dd>Save a simple tabular (space-delimited) file summarizing the per-domain output, with one data line per homologous domain detected in a query sequence for each homologous model.  </dd> 
<dt><b>--acc</b></dt> 
<dd>Use accessions instead of names in the main output, where available for profiles and/or sequences.  </dd> 
<dt><b>--noali</b></dt> 
<dd>Omit the alignment section from the main output. This can greatly reduce the output volume.  </dd> 
<dt><b>--notextw</b></dt> 
<dd>Unlimit the length of each line in the main output. The default is a limit of 120 characters per line, which helps in displaying the output cleanly on terminals and in editors, but can truncate target profile description lines.  </dd> 
<dt><b>--textw</b><i> &lt;n&gt;</i></dt> 
<dd>Set the main output's line length limit to <i>&lt;n&gt;</i> characters per line. The default is 120.    </dd>
</dl> <h2>OPTIONS CONTROLLING SCORING SYSTEM</h2>
<p>The probability model in <b>phmmer</b> is constructed by inferring residue probabilities from a standard 20x20 substitution score matrix, plus two additional parameters for position-independent gap open and gap extend probabilities.</p>

<dl> 
<dt><b>--popen</b><i> &lt;x&gt;</i></dt> 
<dd>Set the gap open probability for a single sequence query model to <i>&lt;x&gt;</i>. The default is 0.02. <i>&lt;x&gt;</i> must be &gt;= 0 and &lt; 0.5.  </dd> 
<dt><b>--pextend</b><i> &lt;x&gt;</i></dt> 
<dd>Set the gap extend probability for a single sequence query model to <i>&lt;x&gt;</i>. The default is 0.4. <i>&lt;x&gt;</i> must be &gt;= 0 and &lt; 1.0.  </dd> 
<dt><b>--mx</b><i> &lt;s&gt;</i></dt> 
<dd>Obtain residue alignment probabilities from the built-in substitution matrix named <i>&lt;s&gt;</i>. Several standard matrices are built-in, and do not need to be read from files. The matrix name <i>&lt;s&gt;</i> can be PAM30, PAM70, PAM120, PAM240, BLOSUM45, BLOSUM50, BLOSUM62, BLOSUM80, or BLOSUM90. Only one of the <b>--mx</b> and <b>--mxfile</b> options may be used.  </dd> 
<dt><b>--mxfile</b><i> mxfile</i></dt> 
<dd>Obtain residue alignment probabilities from the substitution matrix in file <i>mxfile</i>. The default score matrix is BLOSUM62 (this matrix is internal to HMMER and does not have to be available as a file). The format of a substitution matrix <i>mxfile</i> is the standard format accepted by BLAST, FASTA, and other sequence analysis software. See ftp.ncbi.nlm.nih.gov/blast/matrices/ for example files. (The only exception: we require matrices to be square, so for DNA, use files like NCBI's NUC.4.4, not NUC.4.2.)    </dd>
</dl> <h2>OPTIONS CONTROLLING REPORTING THRESHOLDS</h2>
<p>Reporting thresholds control which hits are reported in output files (the main output, <b>--tblout</b>, and <b>--domtblout</b>). Sequence hits and domain hits are ranked by statistical significance (E-value) and output is generated in two sections called per-target and per-domain output. In per-target output, by default, all sequence hits with an E-value &lt;= 10 are reported. In the per-domain output, for each target that has passed per-target reporting thresholds, all domains satisfying per-domain reporting thresholds are reported. By default, these are domains with conditional E-values of &lt;= 10. The following options allow you to change the default E-value reporting thresholds, or to use bit score thresholds instead.</p>

<dl> 
<dt><b>-E</b><i> &lt;x&gt;</i></dt> 
<dd>In the per-target output, report target sequences with an E-value of &lt;= <i>&lt;x&gt;</i>. The default is 10.0, meaning that on average, about 10 false positives will be reported per query, so you can see the top of the noise and decide for yourself if it's really noise.  </dd> 
<dt><b>-T</b><i> &lt;x&gt;</i></dt> 
<dd>Instead of thresholding per-profile output on E-value, instead report target sequences with a bit score of &gt;= <i>&lt;x&gt;</i>.  </dd> 
<dt><b>--domE</b><i> &lt;x&gt;</i></dt> 
<dd>In the per-domain output, for target sequences that have already satisfied the per-profile reporting threshold, report individual domains with a conditional E-value of &lt;= <i>&lt;x&gt;</i>. The default is 10.0. A conditional E-value means the expected number of additional false positive domains in the smaller search space of those comparisons that already satisfied the per-target reporting threshold (and thus must have at least one homologous domain already).  </dd> 
<dt><b>--domT</b><i> &lt;x&gt;</i></dt> 
<dd>Instead of thresholding per-domain output on E-value, instead report domains with a bit score of &gt;= <i>&lt;x&gt;</i>.  </dd>
</dl> <h2>OPTIONS CONTROLLING INCLUSION THRESHOLDS</h2>
<p>Inclusion thresholds are stricter than reporting thresholds. They control which hits are included in any output multiple alignment (the <b>-A</b> option) and which domains are marked as significant (&quot;!&quot;) as opposed to questionable (&quot;?&quot;) in domain output.</p>

<dl> 
<dt><b>--incE</b><i> &lt;x&gt;</i></dt> 
<dd>Use an E-value of &lt;= <i>&lt;x&gt;</i> as the per-target inclusion threshold. The default is 0.01, meaning that on average, about 1 false positive would be expected in every 100 searches with different query sequences.  </dd> 
<dt><b>--incT</b><i> &lt;x&gt;</i></dt> 
<dd>Instead of using E-values for setting the inclusion threshold, instead use a bit score of &gt;= <i>&lt;x&gt;</i> as the per-target inclusion threshold. By default this option is unset.  </dd> 
<dt><b>--incdomE</b><i> &lt;x&gt;</i></dt> 
<dd>Use a conditional E-value of &lt;= <i>&lt;x&gt;</i> as the per-domain inclusion threshold, in targets that have already satisfied the overall per-target inclusion threshold. The default is 0.01.  </dd> 
<dt><b>--incdomT</b><i> &lt;x&gt;</i></dt> 
<dd>Instead of using E-values, use a bit score of &gt;= <i>&lt;x&gt;</i> as the per-domain inclusion threshold. By default this option is unset.     </dd>
</dl> <h2>OPTIONS CONTROLLING THE ACCELERATION PIPELINE</h2>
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
<dd>Turn off the bias filter. This increases sensitivity somewhat, but can come at a high cost in speed, especially if the query has biased residue composition (such as a repetitive sequence region, or if it is a membrane protein with large regions of hydrophobicity). Without the bias filter, too many sequences may pass the filter with biased queries, leading to slower than expected performance as the computationally intensive Forward/Backward algorithms shoulder an abnormally heavy load.     </dd>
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
<dd>Sets the tail mass fraction to fit in the simulation that estimates the location parameter tau for Forward evalues. Default is 0.04.     </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>--nonull2</b></dt> 
<dd>Turn off the null2 score corrections for biased composition.  </dd> 
<dt><b>-Z</b><i> &lt;x&gt;</i></dt> 
<dd>Assert that the total number of targets in your searches is <i>&lt;x&gt;</i>, for the purposes of per-sequence E-value calculations, rather than the actual number of targets seen.  </dd> 
<dt><b>--domZ</b><i> &lt;x&gt;</i></dt> 
<dd>Assert that the total number of targets in your searches is <i>&lt;x&gt;</i>, for the purposes of per-domain conditional E-value calculations, rather than the number of targets that passed the reporting thresholds.  </dd> 
<dt><b>--seed</b><i> &lt;n&gt;</i></dt> 
<dd>Seed the random number generator with <i>&lt;n&gt;</i>, an integer &gt;= 0. If <i>&lt;n&gt;</i> is &gt;0, any stochastic simulations will be reproducible; the same command will give the same results. If <i>&lt;n&gt;</i> is 0, the random number generator is seeded arbitrarily, and stochastic simulations will vary from run to run of the same command. The default seed is 42.  </dd> 
<dt><b>--qformat</b><i> &lt;s&gt;</i></dt> 
<dd>Assert that input <i>seqfile</i> is in format <i>&lt;s&gt;</i>, bypassing format autodetection. Common choices for <i>&lt;s&gt;</i> include: <b>fasta</b>, <b>embl</b>, <b>genbank.</b> Alignment formats also work; common choices include: <b>stockholm</b>, <b>a2m</b>, <b>afa</b>, <b>psiblast</b>, <b>clustal</b>, <b>phylip</b>. <b>phmmer</b> always uses a single sequence query to start its search, so when the input <i>seqfile</i> is an alignment, <b>phmmer</b> reads it one unaligned query sequence at a time, not as an alignment. For more information, and for codes for some less common formats, see main documentation. The string <i>&lt;s&gt;</i> is case-insensitive (<b>fasta</b> or <b>FASTA</b> both work). <p><b>--tformat</b><i> &lt;s&gt;</i> Assert that target sequence database <i>seqdb</i> is in format <i>&lt;s&gt;</i>, bypassing format autodetection. See <b>--qformat</b> above for list of accepted format codes for <i>&lt;s&gt;</i>.</p>   </dd> 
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
