---
title: "subindel(1)"
name: "subindel"
section: "1"
letter: "s"
url: "/docs/linux/man/1-subindel/"
description: "subindel – toolkit for processing next-gen sequencing data"
---

<p>subindel – toolkit for processing next-gen sequencing data</p> <h2>DESCRIPTION</h2>
<p>SubIndel: detect short and long indels</p> <h3>Usage:</h3>
<dl> 
 
<dd>subindel <b>-i</b> &lt;SAM file&gt; <b>-g</b> &lt;subread index&gt; <b>-o</b> &lt;output VCF&gt; {-d &lt;expected fragment distance&gt;} {-I &lt;max indel length&gt;} {--paired-end}</dd>
</dl> <h3>Example:</h3>
<dl> 
 
<dd>subindel <b>-i</b> my_paired_end_reads.SAM <b>-g</b> my_index <b>-o</b> my_result <b>-d</b> 300 <b>-I</b> 200 <b>--paired-end</b></dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Alexandre Mestiashvili for the Debian distribution and <br/> can be used for any other usage of the program.</p>
