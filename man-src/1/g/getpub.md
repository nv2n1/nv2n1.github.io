---
title: "getpub(1)"
name: "getpub"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getpub/"
description: "getpub – look up Medline entries by UID"
---

<p>getpub – look up Medline entries by UID</p> <h2>SYNOPSIS</h2>
<pre><code>getpub [-] [-b] [-i filename] [-o filename] [-t filename] [-u N]</code></pre><h2>DESCRIPTION</h2>
<p><b>getpub</b> does an lookup for Medline entries by Medline UID. It requires its input to have been indexed by <b>indexpub</b>(1).</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-b</b></dt> 
<dd>Output data is binary (rather than ASCII text) ASN.1.</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Input data (binary Pub-set; default = <b>medline.val</b>)</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Output data (default = <b>stdout</b>)</dd> 
<dt><b>-t</b> <i>filename</i></dt> 
<dd>Input index table (default = <b>medline.idx</b>)</dd> 
<dt><b>-u</b> <i>N</i></dt> 
<dd>Medline UID to find (default = <b>88055872</b>)</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>getmesh</b>(1), <b>indexpub</b>(1)</p>
