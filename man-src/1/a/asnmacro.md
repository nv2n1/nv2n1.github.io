---
title: "asnmacro(1)"
name: "asnmacro"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asnmacro/"
description: "asnmacro – process ASN.1 biological data per Sequin macros"
---

<p>asnmacro – process ASN.1 biological data per Sequin macros</p> <h2>SYNOPSIS</h2>
<pre><code>asnmacro [-] [-b] [-d] [-e] [-i filename] [-k n] [-l n] -m filename [-o filename] [-p path] [-r path] [-s str] [-x str]</code></pre><h2>DESCRIPTION</h2>
<p><b>asnmacro</b> is a command-line tool to run Sequin macros on annotated biological sequence data represented according to NCBI's ASN.1 specifications.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-b</b></dt> 
<dd>Input is Binary</dd> 
<dt><b>-d</b></dt> 
<dd>Output is binary</dd> 
<dt><b>-e</b></dt> 
<dd>Input is a Seq-Entry</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Single input file</dd> 
<dt><b>-k</b> <i>n</i></dt> 
<dd>Skip steps</dd> 
<dt><b>-l</b> <i>n</i></dt> 
<dd>Limit steps</dd> 
<dt><b>-m</b> <i>filename</i></dt> 
<dd>Macro file</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Single Output file</dd> 
<dt><b>-p</b> <i>path</i></dt> 
<dd>Path to multiple input files</dd> 
<dt><b>-r</b> <i>path</i></dt> 
<dd>Path for Results when processing multiple files</dd> 
<dt><b>-s</b> <i>str</i></dt> 
<dd>Suffix for stripped (output) files</dd> 
<dt><b>-x</b> <i>str</i></dt> 
<dd>Suffix for input files with <b>-p</b> (<b>.sqn</b> by default)</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>Psequin</b>(1).</p>
