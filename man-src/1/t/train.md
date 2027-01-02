---
title: "train(1)"
name: "train"
section: "1"
letter: "t"
url: "/docs/linux/man/1-train/"
description: "train – interpretation of DNA Sanger sequencing data"
---

<p>train – interpretation of DNA Sanger sequencing data</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>(Help) This message</dd> 
<dt><b>-nocall</b></dt> 
<dd>Disable base recalling and just use the original called bases read from the input sample file</dd> 
<dt><b>-recalln</b></dt> 
<dd>Disable adding bases to or deleting from the original called sequence. Only recall Ns</dd> 
<dt><b>-recallndb</b></dt> 
<dd>Disable adding bases to or deleting from the original called sequence. Only recall Ns and dye blobs</dd> 
<dt><b>-ladder</b></dt> 
<dd>Similar to <b>-recalln</b>, but all bases, not only Ns will be recalled from original locations</dd> 
<dt><b>-edited_bases</b></dt> 
<dd>Start base recalling from the ABI's edited bases</dd> 
<dt><b>-het</b></dt> 
<dd>Call heterozygous bases</dd> 
<dt><b>-mix</b></dt> 
<dd>Call mixed bases</dd> 
<dt><b>-min_ratio</b> &lt;ratio&gt;</dt> 
<dd>Override the default threshold ratio of heights of the lowest peak to the highest peak at a given position</dd> 
<dt><b>-fr</b> &lt;repeat_fraction&gt; Specify the repeat_fraction</dt> 
<dd>(default is 0.85)</dd> 
<dt><b>-fe</b> &lt;max_frac_of_err&gt; Specify the allowable fraction of errors within the</dt> 
<dd>best alignment region. Default is 0.1. If actual fraction of errors exceeds this vale, the fragment will be rejected (=not used in training process)</dd> 
<dt><b>-o</b> &lt;output_file&gt;</dt> 
<dd>Specify the name of the output file. By default, the output will be made to stdout</dd> 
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
<dt><b>-d</b> &lt;dir&gt;</dt> 
<dd>Read the input sample files from specified directory</dd> 
<dt><b>-p</b> &lt;projectfile&gt;</dt> 
<dd>Specify the name of the projectfile which consists of two columns. Each line in this file contains the full path to the sample file to be processed and the full path to the FASTA file which contains the consensus sequence that should be used with this sample file</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
