---
title: "probcons(1)"
name: "probcons"
section: "1"
letter: "p"
url: "/docs/linux/man/1-probcons/"
description: "probcons – align multiple protein sequences and print to standard output"
---

<p>probcons – align multiple protein sequences and print to standard output</p> <h2>SYNOPSIS</h2>
<pre><code>probcons [OPTION] [MFAFILE] [MFAFILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>probcons</b> is a tool for generating multiple alignments of protein sequences. Using a combination of probabilistic modeling and consistency-based alignment techniques, PROBCONS has achieved the highest accuracies of all alignment methods to date. On the BAliBASE benchmark alignment database, alignments produced by PROBCONS show statistically significant improvement over current programs, containing an average of 7% more correctly aligned columns than those of T-Coffee, 11% more correctly aligned columns than those of CLUSTAL W, and 14% more correctly aligned columns than those of DIALIGN.</p>
<p><b>probcons</b> aligns sequences provided in MFA format. This format consists of multiple sequences. Each sequence in MFA format begins with a single-line description, followed by lines of sequence data. The description line is distinguished from the sequence data by a greater-than (“&gt;”) symbol in the first column.</p> <h2>OPTIONS</h2>
<p><b>-clustalw</b></p>
<p>use CLUSTALW output format instead of MFA</p>
<p><b>-c</b> <b>--consistency</b> <i>REPS</i></p>
<p>use 0 &lt;= <i>REPS</i> &lt;= 5 (default: 2) passes of consistency transformation</p>
<p><b>-ir</b> <b>--iterative-refinement</b> <i>REPS</i></p>
<p>use 0 &lt;= <i>REPS</i> &lt;=1000 (default: 100) passes of iterative-refinement</p>
<p><b>-pre</b> <b>--pre-training</b> <i>REPS</i></p>
<p>use 0 &lt;= <i>REPS</i> &lt;= 20 (default: 0) rounds of pretraining</p>
<p><b>-pairs</b></p>
<p>generate all-pairs pairwise alignments</p>
<p><b>-viterbi</b></p>
<p>use Viterbi algorithm to generate all pairs (automatically enables <b>-pairs</b>)</p>
<p><b>-v</b> <b>--verbose</b></p>
<p>Report progress while aligning (default: off)</p>
<p><b>-annot</b> FILENAME</p>
<p>write annotation for multiple alignment to FILENAME</p>
<p><b>-t</b> <b>--train</b> FILENAME</p>
<p>compute EM transition probabilities, store in FILENAME (default: no training)</p>
<p><b>-e</b> <b>--emissions</b></p>
<p>also reestimate emission probabilities (default: off)</p>
<p><b>-p</b> <b>--paramfile</b> FILENAME</p>
<p>read parameters from FILENAME (default: )</p>
<p><b>-a</b> <b>--alignment-order</b></p>
<p>print sequences in alignment order rather than input order (default: off)</p> <h2>SEE ALSO</h2>
<p>•An experimental version of ProbCons compiled with parameters estimated via unsupervised training on BRAliBASE, <b>probcons-RNA</b>(1), is also distributed in the ProbCons Debian package.</p>

<p>•<b>pc-makegnufile</b>(1), <b>pc-compare</b>(1), <b>pc-project</b>(1).</p> <h2>REFERENCE</h2>
<p>Please cite Do, C.B., Mahabhashyam, M.S.P., Brudno, M., and Batzoglou, S. 2005. PROBCONS: Probabilistic Consistency-based Multiple Sequence Alignment. Genome Research 15: 330-340.</p> <h2>AUTHORS</h2>
<p><b>Chuong Do</b> &lt;chuongdo@cs.stanford.edu&gt;</p>
<p>Wrote probcons in collaboration with Michael Brudno in the research group of Serafim Batzoglou, Department of Computer Science, Stanford University.</p>
<p><b>Charles Plessy</b> &lt;charles-debian-nospam@plessy.org&gt;</p>
<p>Wrote this manpage in DocBook XML for the Debian distribution.</p> <h2>COPYRIGHT</h2>
<p>This program and its manpage are in the public domain.</p>
