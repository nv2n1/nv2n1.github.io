---
title: "hmm2pfam(1)"
name: "hmm2pfam"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmm2pfam/"
description: "hmm2pfam reads a sequence file seqfile and compares each sequence in it, one at a time, against all the HMMs in hmmfile looking for significantly similar sequence matches."
---

<dl> 
<dt>hmm2pfam - search one or more sequences against an HMM database</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>hmm2pfam [options] hmmfile seqfile</code></pre><h2>DESCRIPTION</h2>
<p><b>hmm2pfam</b> reads a sequence file <i>seqfile</i> and compares each sequence in it, one at a time, against all the HMMs in <i>hmmfile</i> looking for significantly similar sequence matches.</p>

<p><i>hmmfile</i> will be looked for first in the current working directory, then in a directory named by the environment variable <i>HMMERDB.</i> This lets administrators install HMM library(s) such as Pfam in a common location.</p>

<p>There is a separate output report for each sequence in <i>seqfile.</i> This report consists of three sections: a ranked list of the best scoring HMMs, a list of the best scoring domains in order of their occurrence in the sequence, and alignments for all the best scoring domains. A sequence score may be higher than a domain score for the same sequence if there is more than one domain in the sequence; the sequence score takes into account all the domains. All sequences scoring above the <i>-E</i> and <i>-T</i> cutoffs are shown in the first list, then <i>every</i> domain found in this list is shown in the second list of domain hits. If desired, E-value and bit score thresholds may also be applied to the domain list using the <i>--domE</i> and <i>--domT</i> options.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print brief help; includes version number and summary of all options, including expert options.  </dd> 
<dt><b>-n</b></dt> 
<dd>Specify that models and sequence are nucleic acid, not protein. Other HMMER programs autodetect this; but because of the order in which <b>hmm2pfam</b> accesses data, it can't reliably determine the correct &quot;alphabet&quot; by itself.  </dd> 
<dt><b>-A</b><i> &lt;n&gt;</i></dt> 
<dd>Limits the alignment output to the <i>&lt;n&gt;</i> best scoring domains. <b>-A0</b> shuts off the alignment output and can be used to reduce the size of output files.  </dd> 
<dt><b>-E</b><i> &lt;x&gt;</i></dt> 
<dd>Set the E-value cutoff for the per-sequence ranked hit list to <i>&lt;x&gt;,</i> where <i>&lt;x&gt;</i> is a positive real number. The default is 10.0. Hits with E-values better than (less than) this threshold will be shown.  </dd> 
<dt><b>-T</b><i> &lt;x&gt;</i></dt> 
<dd>Set the bit score cutoff for the per-sequence ranked hit list to <i>&lt;x&gt;,</i> where <i>&lt;x&gt;</i> is a real number. The default is negative infinity; by default, the threshold is controlled by E-value and not by bit score. Hits with bit scores better than (greater than) this threshold will be shown.  </dd> 
<dt><b>-Z</b><i> &lt;n&gt;</i></dt> 
<dd>Calculate the E-value scores as if we had seen a sequence database of <i>&lt;n&gt;</i> sequences. The default is arbitrarily set to 59021, the size of Swissprot 34.  </dd>
</dl> <h2>EXPERT OPTIONS</h2>
<dl> 
<dt><b>--acc</b></dt> 
<dd>Report HMM accessions instead of names in the output reports. Useful for high-throughput annotation, where the data are being parsed for storage in a relational database.  </dd> 
<dt><b>--compat</b></dt> 
<dd>Use the output format of HMMER 2.1.1, the 1998-2001 public release; provided so 2.1.1 parsers don't have to be rewritten.  </dd> 
<dt><b>--cpu</b><i> &lt;n&gt;</i></dt> 
<dd>Sets the maximum number of CPUs that the program will run on. The default is to use all CPUs in the machine. Overrides the HMMER_NCPU environment variable. Only affects threaded versions of HMMER (the default on most systems).  </dd> 
<dt><b>--cut_ga</b></dt> 
<dd>Use Pfam GA (gathering threshold) score cutoffs. Equivalent to --globT &lt;GA1&gt; --domT &lt;GA2&gt;, but the GA1 and GA2 cutoffs are read from each HMM in <i>hmmfile</i> individually. hmm2build puts these cutoffs there if the alignment file was annotated in a Pfam-friendly alignment format (extended SELEX or Stockholm format) and the optional GA annotation line was present. If these cutoffs are not set in the HMM file, <b>--cut_ga</b> doesn't work.  </dd> 
<dt><b>--cut_tc</b></dt> 
<dd>Use Pfam TC (trusted cutoff) score cutoffs. Equivalent to --globT &lt;TC1&gt; --domT &lt;TC2&gt;, but the TC1 and TC2 cutoffs are read from each HMM in <i>hmmfile</i> individually. hmm2build puts these cutoffs there if the alignment file was annotated in a Pfam-friendly alignment format (extended SELEX or Stockholm format) and the optional TC annotation line was present. If these cutoffs are not set in the HMM file, <b>--cut_tc</b> doesn't work.  </dd> 
<dt><b>--cut_nc</b></dt> 
<dd>Use Pfam NC (noise cutoff) score cutoffs. Equivalent to --globT &lt;NC1&gt; --domT &lt;NC2&gt;, but the NC1 and NC2 cutoffs are read from each HMM in <i>hmmfile</i> individually. hmm2build puts these cutoffs there if the alignment file was annotated in a Pfam-friendly alignment format (extended SELEX or Stockholm format) and the optional NC annotation line was present. If these cutoffs are not set in the HMM file, <b>--cut_nc</b> doesn't work.  </dd> 
<dt><b>--domE</b><i> &lt;x&gt;</i></dt> 
<dd>Set the E-value cutoff for the per-domain ranked hit list to <i>&lt;x&gt;,</i> where <i>&lt;x&gt;</i> is a positive real number. The default is infinity; by default, all domains in the sequences that passed the first threshold will be reported in the second list, so that the number of domains reported in the per-sequence list is consistent with the number that appear in the per-domain list.  </dd> 
<dt><b>--domT</b><i> &lt;x&gt;</i></dt> 
<dd>Set the bit score cutoff for the per-domain ranked hit list to <i>&lt;x&gt;,</i> where <i>&lt;x&gt;</i> is a real number. The default is negative infinity; by default, all domains in the sequences that passed the first threshold will be reported in the second list, so that the number of domains reported in the per-sequence list is consistent with the number that appear in the per-domain list. <i>Important note:</i> only one domain in a sequence is absolutely controlled by this parameter, or by <b>--domT.</b> The second and subsequent domains in a sequence have a de facto bit score threshold of 0 because of the details of how HMMER works. HMMER requires at least one pass through the main model per sequence; to do more than one pass (more than one domain) the multidomain alignment must have a better score than the single domain alignment, and hence the extra domains must contribute positive score. See the Users' Guide for more detail.  </dd> 
<dt><b>--forward</b></dt> 
<dd>Use the Forward algorithm instead of the Viterbi algorithm to determine the per-sequence scores. Per-domain scores are still determined by the Viterbi algorithm. Some have argued that Forward is a more sensitive algorithm for detecting remote sequence homologues; my experiments with HMMER have not confirmed this, however.  </dd> 
<dt><b>--informat</b><i> &lt;s&gt;</i></dt> 
<dd>Assert that the input <i>seqfile</i> is in format <i>&lt;s&gt;;</i> do not run Babelfish format autodection. This increases the reliability of the program somewhat, because the Babelfish can make mistakes; particularly recommended for unattended, high-throughput runs of HMMER. Valid format strings include FASTA, GENBANK, EMBL, GCG, PIR, STOCKHOLM, SELEX, MSF, CLUSTAL, and PHYLIP. See the User's Guide for a complete list.  </dd> 
<dt><b>--null2</b></dt> 
<dd>Turn off the post hoc second null model. By default, each alignment is rescored by a postprocessing step that takes into account possible biased composition in either the HMM or the target sequence. This is almost essential in database searches, especially with local alignment models. There is a very small chance that this postprocessing might remove real matches, and in these cases <b>--null2</b> may improve sensitivity at the expense of reducing specificity by letting biased composition hits through.  </dd> 
<dt><b>--pvm</b></dt> 
<dd>Run on a Parallel Virtual Machine (PVM). The PVM must already be running. The client program <b>hmm2pfam-pvm</b> must be installed on all the PVM nodes. The HMM database <i>hmmfile</i> and an associated GSI index file <i>hmmfile.</i>gsi must also be installed on all the PVM nodes. (The GSI index is produced by the program <b>hmm2index</b>.) Because the PVM implementation is I/O bound, it is highly recommended that each node have a local copy of <i>hmmfile</i> rather than NFS mounting a shared copy. Optional PVM support must have been compiled into HMMER for <b>--pvm</b> to function.  </dd> 
<dt><b>--xnu</b></dt> 
<dd>Turn on XNU filtering of target protein sequences. Has no effect on nucleic acid sequences. In trial experiments, <b>--xnu</b> appears to perform less well than the default post hoc null2 model.     </dd>
</dl> <h2>SEE ALSO</h2>
<p>Master man page, with full list of and guide to the individual man pages: see <b>hmmer2(1).</b></p>
<p>For complete documentation, see the user guide (ftp://selab.janelia.org/pub/software/hmmer/2.3.2/Userguide.pdf); or see the HMMER web page, http://hmmer.janelia.org/.</p>
 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 1992-2003 HHMI/Washington University School of Medicine.
Freely distributed under the GNU General Public License (GPL).</pre>
<p>See the file COPYING in your distribution for details on redistribution conditions.</p>
 <h2>AUTHOR</h2>
<pre>Sean Eddy
HHMI/Dept. of Genetics
Washington Univ. School of Medicine
4566 Scott Ave.
St Louis, MO 63110 USA
http://www.genetics.wustl.edu/eddy/</pre>
