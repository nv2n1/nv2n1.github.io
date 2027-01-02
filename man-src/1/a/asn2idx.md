---
title: "asn2idx(1)"
name: "asn2idx"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asn2idx/"
description: "asn2idx – index ASN.1 Bioseq-sets for fast access to individual sequences"
---

<p>asn2idx – index ASN.1 Bioseq-sets for fast access to individual sequences</p> <h2>SYNOPSIS</h2>
<pre><code>asn2idx [-] [-b] [-d dir] [-f filter] -p path [-r path] [-t] [-x str]</code></pre><h2>DESCRIPTION</h2>
<p><b>asn2idx</b> indexes ASN.1 Bioseq-sets (such as GenBank release files) to speed retrieval of the individual sequences they contain. For each file that it processes, it yields an output file in the same directory with the extension <b>.idx</b>.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-b</b></dt> 
<dd>Bioseq-sets are Binary</dd> 
<dt><b>-d</b> <i>dir</i></dt> 
<dd>Required Subdirectory</dd> 
<dt><b>-f</b> <i>filter</i></dt> 
<dd>Filter (default = <b>gbcon,gbest,gbgss,gbhtg,gbsts</b>)</dd> 
<dt><b>-p</b> <i>path</i></dt> 
<dd>Path to Files</dd> 
<dt><b>-p</b> <i>path</i></dt> 
<dd>Path for Results</dd> 
<dt><b>-t</b></dt> 
<dd>Recurse</dd> 
<dt><b>-x</b> <i>str</i></dt> 
<dd>File Selection Substring (default = <b>.aso</b>)</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asn2asn</b>(1), <b>asndhuff</b>(1).</p>
