---
title: "ParseHeaders.py(1)"
name: "parseheaders-py"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parseheaders-py/"
description: "ParseHeaders.py – Parses pRESTO annotations in FASTA/FASTQ sequence headers"
---

<p>ParseHeaders.py – Parses pRESTO annotations in FASTA/FASTQ sequence headers</p> <h2>DESCRIPTION</h2>
<p>usage: ParseHeaders.py [--version] [-h] ...</p>
<p>Parses pRESTO annotations in FASTA/FASTQ sequence headers</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>Annotation operation</dd>
</dl>
<dl> 
<dt>add</dt> 
<dd>Adds field/value pairs to header annotations</dd> 
<dt>collapse</dt> 
<dd>Collapses header annotations with multiple entries</dd> 
<dt>copy</dt> 
<dd>Copies header annotation fields</dd> 
<dt>delete</dt> 
<dd>Deletes fields from header annotations</dd> 
<dt>expand</dt> 
<dd>Expands annotation fields with multiple values</dd> 
<dt>merge</dt> 
<dd>Merge multiple annotations fields into a single field</dd> 
<dt>rename</dt> 
<dd>Renames header annotation fields</dd> 
<dt>table</dt> 
<dd>Writes sequence headers to a table</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>reheader-pass</dd> 
 
<dd>reads passing annotation operation and modified accordingly.</dd> 
 
<dd>reheader-fail</dd> 
 
<dd>raw reads failing annotation operation.</dd> 
 
<dd>headers</dd> 
 
<dd>tab delimited table of the selected annotations.</dd>
</dl> <h3>output annotation fields:</h3>
<dl> 
 
<dd>&lt;user defined&gt;</dd> 
 
<dd>annotation fields specified by the <b>-f</b> argument.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
