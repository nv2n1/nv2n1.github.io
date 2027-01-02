---
title: "hmmsearch(1)"
name: "hmmsearch"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmmsearch/"
description: "hmmsearch – search profile(s) against a sequence database"
---

<p>hmmsearch – search profile(s) against a sequence database</p>

 <h2>SYNOPSIS</h2>
<pre><code>hmmsearch [options] hmmfile seqdb</code></pre><h2>DESCRIPTION</h2>
<p><b>hmmsearch</b> is used to search one or more profiles against a sequence database. For each profile in <i>hmmfile</i>, use that query profile to search the target database of sequences in <i>seqdb</i>, and output ranked lists of the sequences with the most significant matches to the profile. To build profiles from multiple alignments, see <b>hmmbuild</b>.</p>

<p>Either the query <i>hmmfile</i> or the target <i>seqdb</i> may be '-' (a dash character), in which case the query profile or target database input will be read from a stdin pipe instead of from a file. Only one input source can come through stdin, not both. An exception is that if the <i>hmmfile</i> contains more than one profile query, then <i>seqdb</i> cannot come from stdin, because we can't rewind the streaming target database to search it with another profile.</p>

<p>The output format is designed to be human-readable, but is often so voluminous that reading it is impractical, and parsing it is a pain. The <b>--tblout</b> and <b>--domtblout</b> options save output in simple tabular formats that are concise and easier to parse. The <b>-o</b> option allows redirecting the main output, including throwing it away in /dev/null.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.    </dd>
</dl> <h2>OPTIONS FOR CONTROLLING OUTPUT</h2>
<dl> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Direct the main human-readable output to a file <i>&lt;f&gt;</i> instead of the default stdout.  </dd> 
<dt><b>-A</b><i> &lt;f&gt;</i></dt> 
<dd>Save a multiple alignment of all significant hits (those satisfying <i>inclusion thresholds</i>) to the file <i>&lt;f&gt;</i>.  </dd> 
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
</dl> <h2>OPTIONS CONTROLLING REPORTING THRESHOLDS</h2>
<p>Reporting thresholds control which hits are reported in output files (the main output, <b>--tblout</b>, and <b>--domtblout</b>). Sequence hits and domain hits are ranked by statistical significance (E-value) and output is generated in two sections called per-target and per-domain output. In per-target output, by default, all sequence hits with an E-value &lt;= 10 are reported. In the per-domain output, for each target that has passed per-target reporting thresholds, all domains satisfying per-domain reporting thresholds are reported. By default, these are domains with conditional E-values of &lt;= 10. The following options allow you to change the default E-value reporting thresholds, or to use bit score thresholds instead.</p>

<dl> 
<dt><b>-E</b><i> &lt;x&gt;</i></dt> 
<dd>In the per-target output, report target sequences with an E-value of &lt;= <i>&lt;x&gt;</i>. The default is 10.0, meaning that on average, about 10 false positives will be reported per query, so you can see the top of the noise and decide for yourself if it's really noise.  </dd> 
<dt><b>-T</b><i> &lt;x&gt;</i></dt> 
<dd>Instead of thresholding per-profile output on E-value, instead report target sequences with a bit score of &gt;= <i>&lt;x&gt;</i>.  </dd> 
<dt><b>--domE</b><i> &lt;x&gt;</i></dt> 
<dd>In the per-domain output, for target sequences that have already satisfied the per-profile reporting threshold, report individual domains with a conditional E-value of &lt;= <i>&lt;x&gt;</i>. The default is 10.0. A conditional E-value means the expected number of additional false positive domains in the smaller search space of those comparisons that already satisfied the per-target reporting threshold (and thus must have at least one homologous domain already).   </dd> 
<dt><b>--domT</b><i> &lt;x&gt;</i></dt> 
<dd>Instead of thresholding per-domain output on E-value, instead report domains with a bit score of &gt;= <i>&lt;x&gt;</i>.     </dd>
</dl> <h2>OPTIONS FOR INCLUSION THRESHOLDS</h2>
<p>Inclusion thresholds are stricter than reporting thresholds. Inclusion thresholds control which hits are considered to be reliable enough to be included in an output alignment or a subsequent search round, or marked as significant (&quot;!&quot;) as opposed to questionable (&quot;?&quot;) in domain output.</p>

<dl> 
<dt><b>--incE</b><i> &lt;x&gt;</i></dt> 
<dd>Use an E-value of &lt;= <i>&lt;x&gt;</i> as the per-target inclusion threshold. The default is 0.01, meaning that on average, about 1 false positive would be expected in every 100 searches with different query sequences.  </dd> 
<dt><b>--incT</b><i> &lt;x&gt;</i></dt> 
<dd>Instead of using E-values for setting the inclusion threshold, instead use a bit score of &gt;= <i>&lt;x&gt;</i> as the per-target inclusion threshold. By default this option is unset.  </dd> 
<dt><b>--incdomE</b><i> &lt;x&gt;</i></dt> 
<dd>Use a conditional E-value of &lt;= <i>&lt;x&gt;</i> as the per-domain inclusion threshold, in targets that have already satisfied the overall per-target inclusion threshold. The default is 0.01.  </dd> 
<dt><b>--incdomT</b><i> &lt;x&gt;</i></dt> 
<dd>Instead of using E-values, use a bit score of &gt;= <i>&lt;x&gt;</i> as the per-domain inclusion threshold.    </dd>
</dl> <h2>OPTIONS FOR MODEL-SPECIFIC SCORE THRESHOLDING</h2>
<p>Curated profile databases may define specific bit score thresholds for each profile, superseding any thresholding based on statistical significance alone.</p>
<p>To use these options, the profile must contain the appropriate (GA, TC, and/or NC) optional score threshold annotation; this is picked up by <b>hmmbuild</b> from Stockholm format alignment files. Each thresholding option has two scores: the per-sequence threshold &lt;x1&gt; and the per-domain threshold &lt;x2&gt; These act as if <b>-T</b><i> &lt;x1&gt;</i> <b>--incT</b><i> &lt;x1&gt;</i> <b>--domT</b><i> &lt;x2&gt;</i> <b>--incdomT</b><i> &lt;x2&gt;</i> has been applied specifically using each model's curated thresholds.</p>

<dl> 
<dt><b>--cut_ga</b></dt> 
<dd>Use the GA (gathering) bit scores in the model to set per-sequence (GA1) and per-domain (GA2) reporting and inclusion thresholds. GA thresholds are generally considered to be the reliable curated thresholds defining family membership; for example, in Pfam, these thresholds define what gets included in Pfam Full alignments based on searches with Pfam Seed models.  </dd> 
<dt><b>--cut_nc</b></dt> 
<dd>Use the NC (noise cutoff) bit score thresholds in the model to set per-sequence (NC1) and per-domain (NC2) reporting and inclusion thresholds. NC thresholds are generally considered to be the score of the highest-scoring known false positive.  </dd> 
<dt><b>--cut_tc</b></dt> 
<dd>Use the TC (trusted cutoff) bit score thresholds in the model to set per-sequence (TC1) and per-domain (TC2) reporting and inclusion thresholds. TC thresholds are generally considered to be the score of the lowest-scoring known true positive that is above all known false positives.     </dd>
</dl> <h2>OPTIONS CONTROLLING THE ACCELERATION PIPELINE</h2>
<p>HMMER3 searches are accelerated in a three-step filter pipeline: the MSV filter, the Viterbi filter, and the Forward filter. The first filter is the fastest and most approximate; the last is the full Forward scoring algorithm. There is also a bias filter step between MSV and Viterbi. Targets that pass all the steps in the acceleration pipeline are then subjected to postprocessing -- domain identification and scoring using the Forward/Backward algorithm.</p>
<p>Changing filter thresholds only removes or includes targets from consideration; changing filter thresholds does not alter bit scores, E-values, or alignments, all of which are determined solely in postprocessing.</p>

<dl> 
<dt><b>--max</b></dt> 
<dd>Turn off all filters, including the bias filter, and run full Forward/Backward postprocessing on every target. This increases sensitivity somewhat, at a large cost in speed.  </dd> 
<dt><b>--F1</b><i> &lt;x&gt;</i></dt> 
<dd>Set the P-value threshold for the MSV filter step. The default is 0.02, meaning that roughly 2% of the highest scoring nonhomologous targets are expected to pass the filter.  </dd> 
<dt><b>--F2</b><i> &lt;x&gt;</i></dt> 
<dd>Set the P-value threshold for the Viterbi filter step. The default is 0.001.  </dd> 
<dt><b>--F3</b><i> &lt;x&gt;</i></dt> 
<dd>Set the P-value threshold for the Forward filter step. The default is 1e-5.  </dd> 
<dt><b>--nobias</b></dt> 
<dd>Turn off the bias filter. This increases sensitivity somewhat, but can come at a high cost in speed, especially if the query has biased residue composition (such as a repetitive sequence region, or if it is a membrane protein with large regions of hydrophobicity). Without the bias filter, too many sequences may pass the filter with biased queries, leading to slower than expected performance as the computationally intensive Forward/Backward algorithms shoulder an abnormally heavy load.    </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>--nonull2</b></dt> 
<dd>Turn off the null2 score corrections for biased composition.  </dd> 
<dt><b>-Z</b><i> &lt;x&gt;</i></dt> 
<dd>Assert that the total number of targets in your searches is <i>&lt;x&gt;</i>, for the purposes of per-sequence E-value calculations, rather than the actual number of targets seen.  </dd> 
<dt><b>--domZ</b><i> &lt;x&gt;</i></dt> 
<dd>Assert that the total number of targets in your searches is <i>&lt;x&gt;</i>, for the purposes of per-domain conditional E-value calculations, rather than the number of targets that passed the reporting thresholds.  </dd> 
<dt><b>--seed</b><i> &lt;n&gt;</i></dt> 
<dd>Set the random number seed to <i>&lt;n&gt;</i>. Some steps in postprocessing require Monte Carlo simulation. The default is to use a fixed seed (42), so that results are exactly reproducible. Any other positive integer will give different (but also reproducible) results. A choice of 0 uses a randomly chosen seed.  </dd> 
<dt><b>--tformat</b><i> &lt;s&gt;</i></dt> 
<dd>Assert that target sequence file <i>seqfile</i> is in format <i>&lt;s&gt;</i>, bypassing format autodetection. Common choices for <i>&lt;s&gt;</i> include: <b>fasta</b>, <b>embl</b>, <b>genbank.</b> Alignment formats also work; common choices include: <b>stockholm</b>, <b>a2m</b>, <b>afa</b>, <b>psiblast</b>, <b>clustal</b>, <b>phylip</b>. For more information, and for codes for some less common formats, see main documentation. The string <i>&lt;s&gt;</i> is case-insensitive (<b>fasta</b> or <b>FASTA</b> both work).  </dd> 
<dt><b>--cpu</b><i> &lt;n&gt;</i></dt> 
<dd>Set the number of parallel worker threads to <i>&lt;n&gt;</i>. On multicore machines, the default is 2. You can also control this number by setting an environment variable, <i>HMMER_NCPU</i>. There is also a master thread, so the actual number of threads that HMMER spawns is <i>&lt;n&gt;</i>+1. <p>This option is not available if HMMER was compiled with POSIX threads support turned off.</p>   </dd> 
<dt><b>--stall</b></dt> 
<dd>For debugging the MPI master/worker version: pause after start, to enable the developer to attach debuggers to the running master and worker(s) processes. Send SIGCONT signal to release the pause. (Under gdb: <b>(gdb) signal SIGCONT</b>) (Only available if optional MPI support was enabled at compile-time.)    </dd> 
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
