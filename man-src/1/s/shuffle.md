---
title: "shuffle(1)"
name: "shuffle"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shuffle/"
description: "shuffle reads a sequence file seqfile, randomizes each sequence, and prints the randomized sequences in FASTA format on standard output."
---

<dl> 
<dt>shuffle - randomize the sequences in a sequence file</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>shuffle [options] seqfile</code></pre><h2>DESCRIPTION</h2>
<p><b>shuffle</b> reads a sequence file <i>seqfile,</i> randomizes each sequence, and prints the randomized sequences in FASTA format on standard output. The sequence names are unchanged; this allows you to track down the source of each randomized sequence if necessary.</p>

<p>The default is to simply shuffle each input sequence, preserving monosymbol composition exactly. To shuffle each sequence while preserving both its monosymbol and disymbol composition exactly, use the <i>-d</i> option.</p>

<p>The <i>-0</i> and <i>-1</i> options allow you to generate sequences with the same Markov properties as each input sequence. With <i>-0,</i> for each input sequence, 0th order Markov statistics are collected (e.g. symbol composition), and a new sequence is generated with the same composition. With <i>-1,</i> the generated sequence has the same 1st order Markov properties as the input sequence (e.g. the same disymbol frequencies).</p>

<p>Note that the default and <i>-0,</i> or <i>-d</i> and <i>-1,</i> are similar; the shuffling algorithms preserve composition exactly, while the Markov algorithms only expect to generate a sequence of similar composition on average.</p>

<p>Other shuffling algorithms are also available, as documented below in the options.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-0</b></dt> 
<dd>Calculate 0th order Markov frequencies of each input sequence (e.g. residue composition); generate output sequence using the same 0th order Markov frequencies.  </dd> 
<dt><b>-1</b></dt> 
<dd>Calculate 1st order Markov frequencies for each input sequence (e.g. diresidue composition); generate output sequence using the same 1st order Markov frequencies. The first residue of the output sequence is always the same as the first residue of the input sequence.  </dd> 
<dt><b>-d</b></dt> 
<dd>Shuffle the input sequence while preserving both monosymbol and disymbol composition exactly. Uses an algorithm published by S.F. Altschul and B.W. Erickson, Mol. Biol. Evol. 2:526-538, 1985.  </dd> 
<dt><b>-h</b></dt> 
<dd>Print brief help; includes version number and summary of all options, including expert options.  </dd> 
<dt><b>-l</b></dt> 
<dd>Look only at the length of each input sequence; generate an i.i.d. output protein sequence of that length, using monoresidue frequencies typical of proteins (taken from Swissprot 35).  </dd> 
<dt><b>-n</b><i> &lt;n&gt;</i></dt> 
<dd>Make <i>&lt;n&gt;</i> different randomizations of each input sequence in <i>seqfile,</i> rather than the default of one.  </dd> 
<dt><b>-r</b></dt> 
<dd>Generate the output sequence by reversing the input sequence. (Therefore only one &quot;randomization&quot; per input sequence is possible, so it's not worth using <i>-n</i> if you use reversal.)  </dd> 
<dt><b>-t</b><i> &lt;n&gt;</i></dt> 
<dd>Truncate each input sequence to a fixed length of exactly <i>&lt;n&gt;</i> residues. If the input sequence is shorter than <i>&lt;n&gt;</i> it is discarded (therefore the output file may contain fewer sequences than the input file). If the input sequence is longer than <i>&lt;n&gt;</i> a contiguous subsequence is randomly chosen.  </dd> 
<dt><b>-w</b><i> &lt;n&gt;</i></dt> 
<dd>Regionally shuffle each input sequence in window sizes of <i>&lt;n&gt;,</i> preserving local residue composition in each window. Probably a better shuffling algorithm for biosequences with nonstationary residue composition (e.g. composition that is varying along the sequence, such as between different isochores in human genome sequence).  </dd> 
<dt><b>-B</b></dt> 
<dd>(Babelfish). Autodetect and read a sequence file format other than the default (FASTA). Almost any common sequence file format is recognized (including Genbank, EMBL, SWISS-PROT, PIR, and GCG unaligned sequence formats, and Stockholm, GCG MSF, and Clustal alignment formats). See the printed documentation for a complete list of supported formats.  </dd>
</dl> <h2>EXPERT OPTIONS</h2>
<dl> 
<dt><b>--informat</b><i> &lt;s&gt;</i></dt> 
<dd>Specify that the sequence file is in format <i>&lt;s&gt;,</i> rather than the default FASTA format. Common examples include Genbank, EMBL, GCG, PIR, Stockholm, Clustal, MSF, or PHYLIP; see the printed documentation for a complete list of accepted format names. This option overrides the default expected format (FASTA) and the <i>-B</i> Babelfish autodetection option.  </dd> 
<dt><b>--nodesc</b></dt> 
<dd>Do not output any sequence description in the output file, only the sequence names.  </dd> 
<dt><b>--seed</b><i> &lt;s&gt;</i></dt> 
<dd>Set the random number seed to <i>&lt;s&gt;.</i> If you want reproducible results, use the same seed each time. By default, <b>shuffle</b> uses a different seed each time, so does not generate the same output in subsequent runs with the same input.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>afetch</b>(1), <b>alistat</b>(1), <b>compalign</b>(1), <b>compstruct</b>(1), <b>revcomp</b>(1), <b>seqsplit</b>(1), <b>seqstat</b>(1), <b>sfetch</b>(1), <b>sindex</b>(1), <b>sreformat</b>(1), <b>stranslate</b>(1), <b>weight</b>(1).</p>
 <h2>AUTHOR</h2>
<p>Biosquid and its documentation are Copyright (C) 1992-2003 HHMI/Washington University School of Medicine Freely distributed under the GNU General Public License (GPL) See COPYING in the source code distribution for more details, or contact me.</p>

<pre>Sean Eddy
HHMI/Department of Genetics
Washington University School of Medicine
4444 Forest Park Blvd., Box 8510
St Louis, MO 63108 USA
Phone: 1-314-362-7666
FAX  : 1-314-362-2157
Email: eddy@genetics.wustl.edu</pre>
