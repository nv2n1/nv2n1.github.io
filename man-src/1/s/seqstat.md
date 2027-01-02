---
title: "seqstat(1)"
name: "seqstat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seqstat/"
description: "seqstat reads a sequence file seqfile and shows a number of simple statistics about it."
---

<dl> 
<dt>seqstat - show statistics and format for a sequence file</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>seqstat [options] seqfile</code></pre><h2>DESCRIPTION</h2>
<p><b>seqstat</b> reads a sequence file <i>seqfile</i> and shows a number of simple statistics about it.</p>

<p>The printed statistics include the name of the format, the residue type of the first sequence (protein, RNA, or DNA), the number of sequences, the total number of residues, and the average and range of the sequence lengths.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Show additional verbose information: a table with one line per sequence showing name, length, and description line. These lines are prefixed with a * character to enable easily <b>grep'</b>ing them out and sorting them.  </dd> 
<dt><b>-h</b></dt> 
<dd>Print brief help; includes version number and summary of all options, including expert options.  </dd> 
<dt><b>-B</b></dt> 
<dd>(Babelfish). Autodetect and read a sequence file format other than the default (FASTA). Almost any common sequence file format is recognized (including Genbank, EMBL, SWISS-PROT, PIR, and GCG unaligned sequence formats, and Stockholm, GCG MSF, and Clustal alignment formats). See the printed documentation for a complete list of supported formats.  </dd>
</dl> <h2>EXPERT OPTIONS</h2>
<dl> 
<dt><b>--informat</b><i> &lt;s&gt;</i></dt> 
<dd>Specify that the sequence file is in format <i>&lt;s&gt;,</i> rather than the default FASTA format. Common examples include Genbank, EMBL, GCG, PIR, Stockholm, Clustal, MSF, or PHYLIP; see the printed documentation for a complete list of accepted format names. This option overrides the default expected format (FASTA) and the <i>-B</i> Babelfish autodetection option.  </dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress the verbose header (program name, release number and date, the parameters and options in effect).  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>afetch</b>(1), <b>alistat</b>(1), <b>compalign</b>(1), <b>compstruct</b>(1), <b>revcomp</b>(1), <b>seqsplit</b>(1), <b>sfetch</b>(1), <b>shuffle</b>(1), <b>sindex</b>(1), <b>sreformat</b>(1), <b>stranslate</b>(1), <b>weight</b>(1).</p>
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
