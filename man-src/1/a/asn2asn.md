---
title: "asn2asn(1)"
name: "asn2asn"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asn2asn/"
description: "asn2asn – convert NCBI data between text and binary ASN.1"
---

<p>asn2asn – convert NCBI data between text and binary ASN.1</p> <h2>SYNOPSIS</h2>
<pre><code>asn2asn [-] [-b] [-e] [-i filename] [-l filename] [-o filename] [-s] [-x]</code></pre><h2>DESCRIPTION</h2>
<p><b>asn2asn</b> converts data in NCBI's ASN.1 format between binary and text subformats, or to isomorphic XML.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-b</b></dt> 
<dd>Input asnfile in binary mode</dd> 
<dt><b>-e</b></dt> 
<dd>Input is a Seq-entry</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Read input from <i>filename</i> rather than stdin</dd> 
<dt><b>-l</b> <i>filename</i></dt> 
<dd>Log errors to <i>filename</i></dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Write output to <i>filename</i> rather than stdout</dd> 
<dt><b>-s</b></dt> 
<dd>Output asnfile in binary mode</dd> 
<dt><b>-x</b></dt> 
<dd>Output XML instead of ASN.1</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asn2ff</b>(1), <b>asn2gb</b>(1), <b>asn2xml</b>(1), <b>asndhuff</b>(1)</p>
