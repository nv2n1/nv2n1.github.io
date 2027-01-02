---
title: "hmm2align(1)"
name: "hmm2align"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmm2align/"
description: "hmm2align reads an HMM file from hmmfile and a set of sequences from seqfile, aligns the sequences to the profile HMM, and outputs a multiple sequence alignment."
---

<dl> 
<dt>hmm2align - align sequences to an HMM profile</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>hmm2align [options] hmm2file seqfile</code></pre><h2>DESCRIPTION</h2>
<p><b>hmm2align</b> reads an HMM file from <i>hmmfile</i> and a set of sequences from <i>seqfile,</i> aligns the sequences to the profile HMM, and outputs a multiple sequence alignment.</p>

<p><i>seqfile</i> may be in any unaligned or aligned file format accepted by HMMER. If it is in a multiple alignment format (e.g. Stockholm, MSF, SELEX, ClustalW), the existing alignment is ignored (i.e., the sequences are read as if they were unaligned - hmm2align will align them the way it wants).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print brief help; includes version number and summary of all options, including expert options.  </dd> 
<dt><b>-m</b></dt> 
<dd>Include in the alignment only those symbols aligned to match states. Do not show symbols assigned to insert states.  </dd> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Save alignment to file <i>&lt;f&gt;</i> instead of to standard output.  </dd> 
<dt><b>-q</b></dt> 
<dd>quiet; suppress all output except the alignment itself. Useful for piping or redirecting the output.  </dd>
</dl> <h2>EXPERT OPTIONS</h2>
<dl> 
<dt><b>--informat</b><i> &lt;s&gt;</i></dt> 
<dd>Assert that the input <i>seqfile</i> is in format <i>&lt;s&gt;;</i> do not run Babelfish format autodection. This increases the reliability of the program somewhat, because the Babelfish can make mistakes; particularly recommended for unattended, high-throughput runs of HMMER. Valid format strings include FASTA, GENBANK, EMBL, GCG, PIR, STOCKHOLM, SELEX, MSF, CLUSTAL, and PHYLIP. See the User's Guide for a complete list.  </dd> 
<dt><b>--mapali</b><i> &lt;f&gt;</i></dt> 
<dd>Reads an alignment from file <i>&lt;f&gt;</i> and aligns it as a single object to the HMM; e.g. the alignment in <i>&lt;f&gt;</i> is held fixed. This allows you to align sequences to a model with <b>hmm2align</b> and view them in the context of an existing trusted multiple alignment. The alignment to the alignment is defined by a &quot;map&quot; kept in the HMM, and so is fast and guaranteed to be consistent with the way the HMM was constructed from the alignment. The alignment in the file <i>&lt;f&gt;</i> must be exactly the alignment that the HMM was built from. Compare the <b>--withali</b> option.  </dd> 
<dt><b>--oneline</b></dt> 
<dd>Output the alignment with one line per sequence, rather than interleaving the sequence alignment blocks. Only affects Stockholm format output.  </dd> 
<dt><b>--outformat</b><i> &lt;s&gt;</i></dt> 
<dd>Output the alignment in format <i>&lt;s&gt;.</i> The default is Stockholm format. Valid formats include Stockholm, SELEX, MSF, Clustal, Phylip, and A2M.  </dd> 
<dt><b>--withali</b><i> &lt;f&gt;</i></dt> 
<dd>Reads an alignment from file <i>&lt;f&gt;</i> and aligns it as a single object to the HMM; e.g. the alignment in <i>&lt;f&gt;</i> is held fixed. This allows you to align sequences to a model with <b>hmm2align</b> and view them in the context of an existing trusted multiple alignment. The alignment to the alignment is done with a heuristic (nonoptimal) dynamic programming procedure, which may be somewhat slow and is not guaranteed to be completely consistent with the way the HMM was constructed (though it should be quite close). However, any alignment can be used, not just the alignment that the HMM was built from. Compare the <b>--mapali</b> option.   </dd>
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
