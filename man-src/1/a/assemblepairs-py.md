---
title: "AssemblePairs.py(1)"
name: "assemblepairs-py"
section: "1"
letter: "a"
url: "/docs/linux/man/1-assemblepairs-py/"
description: "AssemblePairs.py – Assembles paired-end reads into a single sequence"
---

<p>AssemblePairs.py – Assembles paired-end reads into a single sequence</p> <h2>DESCRIPTION</h2>
<p>usage: AssemblePairs.py [--version] [-h] ...</p>
<p>Assembles paired-end reads into a single sequence</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>Assembly method</dd>
</dl>
<dl> 
<dt>align</dt> 
<dd>Assemble pairs by aligning ends.</dd> 
<dt>join</dt> 
<dd>Assemble pairs by concatenating ends.</dd>
<dd>reference</dd> 
 
<dd>Assemble pairs by aligning reads against a reference database.</dd> 
 
<dd>sequential</dd> 
 
<dd>Assemble pairs by first attempting de novo assembly, then reference guided assembly.</dd></dl> <h3>output files:</h3>
<dl> 
 
<dd>assemble-pass</dd> 
 
<dd>successfully assembled reads.</dd> 
 
<dd>assemble-fail</dd> 
 
<dd>raw reads failing paired-end assembly.</dd>
</dl> <h3>output annotation fields:</h3>
<dl> 
 
<dd>&lt;user defined&gt;</dd> 
 
<dd>annotation fields specified by the <b>--1f</b> or <b>--2f</b> arguments.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
