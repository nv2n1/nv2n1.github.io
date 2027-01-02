---
title: "SplitSeq.py(1)"
name: "splitseq-py"
section: "1"
letter: "s"
url: "/docs/linux/man/1-splitseq-py/"
description: "SplitSeq.py – Sorts, samples and splits FASTA/FASTQ sequence files"
---

<p>SplitSeq.py – Sorts, samples and splits FASTA/FASTQ sequence files</p> <h2>DESCRIPTION</h2>
<p>usage: SplitSeq.py [--version] [-h] ...</p>
<p>Sorts, samples and splits FASTA/FASTQ sequence files</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>Sequence file operation</dd>
</dl>
<dl> 
<dt>count</dt> 
<dd>Splits sequences files by number of records.</dd> 
<dt>group</dt> 
<dd>Splits sequences files by annotation.</dd> 
<dt>sample</dt> 
<dd>Randomly samples from unpaired sequences files.</dd>
<dd>samplepair</dd> 
 
<dd>Randomly samples from paired-end sequences files.</dd></dl>
<dl> 
<dt>sort</dt> 
<dd>Sorts sequences files by annotation.</dd> 
<dt>select</dt> 
<dd>Selects sequences from sequence files by annotation.</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>part&lt;part&gt;</dd> 
 
<dd>reads partitioned by count, where &lt;part&gt; is the partition number.</dd> 
 
<dd>&lt;field&gt;-&lt;value&gt;</dd> 
 
<dd>reads partitioned by annotation &lt;field&gt; and &lt;value&gt;.</dd> 
 
<dd>under-&lt;number&gt;</dd> 
 
<dd>reads partitioned by numeric threshold where the annotation value is strictly less than the threshold &lt;number&gt;.</dd> 
 
<dd>atleast-&lt;number&gt;</dd> 
 
<dd>reads partitioned by numeric threshold where the annotation value is greater than or equal to the threshold &lt;number&gt;.</dd> 
 
<dd>sorted</dd> 
 
<dd>reads sorted by annotation value.</dd> 
 
<dd>sorted-part&lt;part&gt;</dd> 
 
<dd>reads sorted by annotation value and partitioned by count, where &lt;part&gt; is the partition number.</dd> 
 
<dd>sample&lt;i&gt;-n&lt;count&gt;</dd> 
 
<dd>randomly sampled reads where &lt;i&gt; is a number specifying the sampling instance and &lt;count&gt; is the number of sampled reads.</dd> 
 
<dd>selected</dd> 
 
<dd>reads passing selection criteria.</dd>
</dl> <h3>output annotation fields:</h3>
<dl> 
 
<dd>None</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
