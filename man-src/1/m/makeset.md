---
title: "makeset(1)"
name: "makeset"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeset/"
description: "makeset – build a Bioseq-set from Seq-entries"
---

<p>makeset – build a Bioseq-set from Seq-entries</p> <h2>SYNOPSIS</h2>
<pre><code>makeset [-] [-b F] [-c N] [-d] [-i filename] [-o filename] [-r str]</code></pre><h2>DESCRIPTION</h2>
<p><b>makeset</b> builds an ASN.1 Bioseq-set from a bunch of files containing Seq-entry objects.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-b F</b></dt> 
<dd>Output data as text, not binary</dd> 
<dt><b>-c</b> <i>N</i></dt> 
<dd>Bioseq-set.class (default = <b>255</b> [&quot;other&quot;])</dd> 
<dt><b>-d</b></dt> 
<dd>Input data is binary</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Read list of files from <i>filename</i> (default = <b>stdin</b>)</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Output Bioseq-set (default = <b>stdout</b>)</dd> 
<dt><b>-r</b> <i>str</i></dt> 
<dd>Bioseq-set.release</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p>
