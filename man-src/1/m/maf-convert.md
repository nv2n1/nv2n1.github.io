---
title: "maf-convert(1)"
name: "maf-convert"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maf-convert/"
description: "maf-convert – Convert MAF-format alignments to tabular format"
---

<p>maf-convert – Convert MAF-format alignments to tabular format</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>maf-convert <b>--help</b> maf-convert axt mafFile(s) maf-convert bed mafFile(s) maf-convert blast mafFile(s) maf-convert blasttab mafFile(s) maf-convert blasttab+ mafFile(s) maf-convert chain mafFile(s) maf-convert gff mafFile(s) maf-convert html mafFile(s) maf-convert psl mafFile(s) maf-convert sam mafFile(s) maf-convert tab mafFile(s)</dd>
</dl>
<p>Read MAF-format alignments &amp; write them in another format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-s</b> N, <b>--subject</b>=<i>N</i></dt> 
<dd>which sequence to use as subject/reference</dd> 
<dt><b>-p</b>, <b>--protein</b></dt> 
<dd>assume protein alignments, for psl match counts</dd> 
<dt><b>-j</b> N, <b>--join</b>=<i>N</i></dt> 
<dd>join consecutive co-linear alignments separated by &lt;= N letters</dd> 
<dt><b>-J</b> N, <b>--Join</b>=<i>N</i></dt> 
<dd>join nearest co-linear alignments separated by &lt;= N letters</dd> 
<dt><b>-n</b>, <b>--noheader</b></dt> 
<dd>omit any header lines from the output</dd> 
<dt><b>-d</b>, <b>--dictionary</b></dt> 
<dd>include dictionary of sequence lengths in sam format</dd> 
<dt><b>-f</b> DICTFILE, <b>--dictfile</b>=<i>DICTFILE</i></dt> 
<dd>get sequence dictionary from DICTFILE</dd> 
<dt><b>-r</b> READGROUP, <b>--readgroup</b>=<i>READGROUP</i></dt> 
<dd>read group info for sam format</dd> 
<dt><b>-l</b> LINESIZE, <b>--linesize</b>=<i>LINESIZE</i></dt> 
<dd>line length for blast and html formats (default: 60)</dd>
</dl>
