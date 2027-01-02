---
title: "ectool(8)"
name: "ectool"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ectool/"
description: "ectool – Dumps the RAM of a laptop's Embedded/Environmental Controller (EC)"
---

<p>ectool – Dumps the RAM of a laptop's Embedded/Environmental Controller (EC)</p> <h2>SYNOPSIS</h2>
<pre><code>ectool [-vh?Vidq] [-w 0x&lt;addr&gt; -z 0x&lt;data&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Dumps the RAM of a laptop's Embedded/Environmental Controller (EC)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b> | <b>--version</b>:</dt> 
<dd>print the version</dd> 
<dt><b>-h</b> | <b>--help</b>:</dt> 
<dd>print this help</dd> 
<dt><b>-V</b> | <b>--verbose</b>:</dt> 
<dd>print debug information</dd> 
<dt><b>-p</b> | <b>--getports</b>:</dt> 
<dd>get EC data &amp; cmd ports from <i>/proc/ioports</i></dd> 
<dt><b>-d</b> | <b>--dump</b>:</dt> 
<dd>print RAM</dd> 
<dt><b>-i</b> | <b>--idx</b>:</dt> 
<dd>print IDX RAM &amp; RAM</dd> 
<dt><b>-q</b> | <b>--query</b>:</dt> 
<dd>print query byte</dd> 
<dt><b>-w</b> &lt;addr in hex&gt;</dt> 
<dd>write to addr</dd> 
<dt><b>-z</b> &lt;data in hex&gt;</dt> 
<dd>write to data</dd>
</dl> <h2>AUTHORS</h2>
<pre>coresystems GmbH.
Man page written by Ahmad Khalifa.</pre>
