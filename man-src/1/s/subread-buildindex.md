---
title: "subread-buildindex(1)"
name: "subread-buildindex"
section: "1"
letter: "s"
url: "/docs/linux/man/1-subread-buildindex/"
description: "subread-buildindex – toolkit for processing next-gen sequencing data"
---

<p>subread-buildindex – toolkit for processing next-gen sequencing data</p> <h2>DESCRIPTION</h2>
<p>Version 2.0.4</p>
<p>Usage:</p>
<dl> 
 
<dd>./subread-buildindex [options] <b>-o</b> &lt;basename&gt; {FASTA[.gz] file1}\</dd> 
 
<dd>[FASTA[.gz] file2] ...</dd>
</dl>
<p>Required arguments:</p>
<dl> 
<dt><b>-o</b> &lt;basename&gt;</dt> 
<dd>base name of the index to be created</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-F</b></dt> 
<dd>build a full index for the reference genome. 16bp subreads will be extracted from every position of the reference genome. Size of the index is typically 3 times the size of index built from using the default setting.</dd> 
<dt><b>-B</b></dt> 
<dd>create one block of index. The built index will not be split into multiple pieces. This makes the largest amount of memory be requested when running alignments, but it enables the maximum mapping speed to be achieved. This option overrides <b>-M</b> when it is provided as well.</dd> 
<dt><b>-M</b> &lt;int&gt;</dt> 
<dd>size of requested memory(RAM) in megabytes, 8000 by default.</dd> 
<dt><b>-f</b> &lt;int&gt;</dt> 
<dd>specify the threshold for removing uninformative subreads (highly repetitive 16mers in the reference). 100 by default.</dd> 
<dt><b>-c</b></dt> 
<dd>build a color-space index.</dd> 
<dt><b>-v</b></dt> 
<dd>output version of the program.</dd>
</dl>
<p>For more information about these arguments, please refer to the User Manual.</p> <h2>AUTHOR</h2><p> This manpage was written by Alexandre Mestiashvili for the Debian distribution and <br/> can be used for any other usage of the program.</p>
