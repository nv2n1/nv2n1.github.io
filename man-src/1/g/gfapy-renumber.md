---
title: "gfapy-renumber(1)"
name: "gfapy-renumber"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfapy-renumber/"
description: "gfapy-renumber – Renumber the segments of a GFA assembly graph"
---

<p><b>gfapy-renumber </b>- Renumber the segments of a GFA assembly graph <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>gfapy-renumber [-h] [-o] [--version] gfa</code></pre><h2>DESCRIPTION</h2>
<p>Renumber the segments of a GFA assembly graph. The largest segment is renamed 01, down to the smallest segment 99. The amount of zero-padding required is determined automatically.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>show help message and exit</dd> 
<dt><b><b>-o</b>, <b>--out</b></b></dt> 
<dd>output GFA file (default stdout)</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>show program's version number and exit</dd>
</dl>
