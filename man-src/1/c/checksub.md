---
title: "checksub(1)"
name: "checksub"
section: "1"
letter: "c"
url: "/docs/linux/man/1-checksub/"
description: "checksub – a validator for NCBI ASN.1 Seq-submit data"
---

<p>checksub – a validator for NCBI ASN.1 Seq-submit data</p> <h2>SYNOPSIS</h2>
<pre><code>checksub [-] [-b] -i filename [-o filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>checksub</b> attempts to read a file purporting to contain an NCBI Seq-submit record in text or binary form and print it back out. If the file is invalid, <b>checksub</b> reports an error instead of producing normal output.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-b</b></dt> 
<dd>Input data is binary</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Read input from <i>filename</i></dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Print data (in text form) to <i>filename</i> rather than stdout.</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p>
