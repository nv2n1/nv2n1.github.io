---
title: "FilterSeq.py(1)"
name: "filterseq-py"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filterseq-py/"
description: "FilterSeq.py – Filters sequences in FASTA/FASTQ files"
---

<p>FilterSeq.py – Filters sequences in FASTA/FASTQ files</p> <h2>DESCRIPTION</h2>
<p>usage: FilterSeq.py [--version] [-h] ...</p>
<p>Filters sequences in FASTA/FASTQ files</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>Filtering operation</dd>
</dl>
<dl> 
<dt>length</dt> 
<dd>Filters reads by length.</dd> 
<dt>missing</dt> 
<dd>Filters reads by N or gap character count.</dd> 
<dt>repeats</dt> 
<dd>Filters reads by consecutive nucleotide repeats.</dd> 
<dt>quality</dt> 
<dd>Filters reads by quality score.</dd> 
<dt>maskqual</dt> 
<dd>Masks low quality positions.</dd> 
<dt>trimqual</dt> 
<dd>Trims sequences by quality score decay.</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>&lt;command&gt;-pass</dd> 
 
<dd>reads passing filtering operation and modified accordingly, where &lt;command&gt; is the name of the filtering operation that was run.</dd> 
 
<dd>&lt;command&gt;-fail</dd> 
 
<dd>raw reads failing filtering criteria, where &lt;command&gt; is the name of the filtering operation.</dd>
</dl> <h3>output annotation fields:</h3>
<dl> 
 
<dd>None</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
