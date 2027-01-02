---
title: "dpe(1)"
name: "dpe"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpe/"
description: "terminate – Complex SVs using double paired-end signatures"
---

<p>terminate – Complex SVs using double paired-end signatures</p> <h2>SYNOPSIS</h2>
<pre><code>dpe [OPTIONS] &lt;deldup.bcf&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-? [ <b>--help</b> ]</dt> 
<dd>show help message</dd> 
<dt><b>-s</b> [ <b>--svsize</b> ] arg (=50000)</dt> 
<dd>max. SV size</dd> 
<dt><b>-c</b> [ <b>--carconc</b> ] arg (=0.75)</dt> 
<dd>min. carrier concordance</dd> 
<dt><b>-f</b> [ <b>--outfile</b> ] arg (=&quot;complexSV.bcf&quot;)</dt> 
<dd>complex SV output file</dd>
</dl> <h2>CONTACT</h2>
<p>Tobias Rausch (rausch@embl.de)</p>
