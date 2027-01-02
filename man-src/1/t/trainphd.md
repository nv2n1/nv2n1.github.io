---
title: "trainphd(1)"
name: "trainphd"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trainphd/"
description: "trainphd – interpretation of DNA Sanger sequencing data"
---

<p>trainphd – interpretation of DNA Sanger sequencing data</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>(Help) This message</dd> 
<dt><b>-C</b> &lt;consensusfile&gt;</dt> 
<dd>Specify the name of the FASTA file which contains the consensus sequence</dd> 
<dt><b>-V</b> &lt;vector&gt;</dt> 
<dd>Specify the name of the FASTA file which contains the vector sequence</dd> 
<dt><b>-P</b> &lt;primer&gt;</dt> 
<dd>Specify the name of the FASTA file which contains the primer sequence</dd> 
<dt><b>-S</b> &lt;site&gt;</dt> 
<dd>Specify the name of the FASTA file which contains the restriction site sequence</dd> 
<dt><b>-M</b> &lt;match&gt;</dt> 
<dd>Specify the match premium (default is 10)</dd> 
<dt><b>-X</b> &lt;mismatch&gt;</dt> 
<dd>Specify the mismatch penalty (default is 20)</dd> 
<dt><b>-G</b> &lt;gap_penalty &gt;</dt> 
<dd>Specify the gap initiation or extension penalty (default is 40)</dd> 
<dt><b>-r</b> &lt;repeat_fraction&gt;</dt> 
<dd>Specify the repeat_fraction (default is 0.85)</dd> 
<dt><b>-f</b> &lt;max_frac_of_err&gt;</dt> 
<dd>Specify the allowable fraction of errors within the best alignment region. Default is 0.1. If actual fraction of errors exceeds this vale, the fragment will be rejected (=not used in training process)</dd> 
<dt><b>-a</b> &lt;min_portion_aligned&gt; Instructs trainphd to ignore a read if less than</dt> 
<dd>the specified portion of its bases is aligned with reference sequence (default is 0)</dd> 
<dt><b>-l</b> &lt;min_read_length&gt;</dt> 
<dd>Instructs trainphd to ignore a read of length less than specified number of basepairs (0 by default)</dd> 
<dt><b>-o</b> &lt;output_file&gt;</dt> 
<dd>Specify the name of the output file. By default, the output will be made to stdout</dd> 
<dt><b>-t</b> &lt;tab_dir&gt;</dt> 
<dd>Instructs trainphd extract alternative base calls from TAB files stored in directory tab_dir and to output these calls, together with quality value for each alternative call</dd> 
<dt><b>-d</b> &lt;dir&gt;</dt> 
<dd>Read the input PHD files from specified directory</dd> 
<dt><b>-j</b> &lt;projectfile&gt;</dt> 
<dd>Specify the name of the projectfile which comprises two columns: the full path to the FASTA file which contains the consensus sequence, followed by the full path to the sample file</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
