---
title: "indexpub(1)"
name: "indexpub"
section: "1"
letter: "i"
url: "/docs/linux/man/1-indexpub/"
description: "indexpub – index an ASN.1 Pub-set by Medline UID"
---

<p>indexpub – index an ASN.1 Pub-set by Medline UID</p> <h2>SYNOPSIS</h2>
<pre><code>indexpub [-] [-b F] [-i filename] [-t filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>indexpub</b> indexes an ASN.1 Pub-set by Medline UID for use with <b>getpub</b>(1).</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-b F</b></dt> 
<dd>Input data is ASCII text, not binary.</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Input data (default = <b>medline.val</b>)</dd> 
<dt><b>-t</b> <i>filename</i></dt> 
<dd>Output index table (default = <b>medline.idx</b>)</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>getpub</b>(1)</p>
