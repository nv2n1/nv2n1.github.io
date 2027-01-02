---
title: "trna2sap(1)"
name: "trna2sap"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trna2sap/"
description: "trna2sap – convert tRNAscan-SE output to an ASN.1 Seq-annot object"
---

<p>trna2sap – convert tRNAscan-SE output to an ASN.1 Seq-annot object</p> <h2>SYNOPSIS</h2>
<pre><code>trna2sap [-] [-a] [-c str] [-f str] [-i filename] [-j] [-m str] [-n str] [-o filename] [-p dir] [-r dir] [-s] [-t str] [-u] [-x str]</code></pre><h2>DESCRIPTION</h2>
<p><b>trna2sap</b> reads a text file produced by tRNAscan-SE and produces a corresponding ASN.1 Seq-annot in the format understood by other NCBI tools.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-a</b></dt> 
<dd>Add tRNAscan-SE citation</dd> 
<dt><b>-c</b> <i>str</i></dt> 
<dd>Comment</dd> 
<dt><b>-f</b> <i>str</i></dt> 
<dd>Substring Filter</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Single Input file (standard input by default)</dd> 
<dt><b>-j</b></dt> 
<dd>Just produce a five-column feature table, à la <b>trna2tbl</b>(1).</dd> 
<dt><b>-m</b> <i>str</i></dt> 
<dd>ReMark</dd> 
<dt><b>-n</b> <i>str</i></dt> 
<dd>Annotation Name (normally “tRNA”).</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Single Output file (standard output by default)</dd> 
<dt><b>-p</b> <i>dir</i></dt> 
<dd>Path to files</dd> 
<dt><b>-r</b> <i>dir</i></dt> 
<dd>Path for Results</dd> 
<dt><b>-s</b></dt> 
<dd>Ignore Pseudo tRNAs</dd> 
<dt><b>-t</b> <i>str</i></dt> 
<dd>Annotation Title (normally “tRNAscan-SE”).</dd> 
<dt><b>-u</b></dt> 
<dd>Ignore Undetermined tRNAs</dd> 
<dt><b>-x</b> <i>str</i></dt> 
<dd>File selection suffix with <b>-p</b> (<b>.trna</b> by default).</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>sequin</b>(1), <b>tbl2asn</b>(1), <b>trna2tbl</b>(1).</p>
