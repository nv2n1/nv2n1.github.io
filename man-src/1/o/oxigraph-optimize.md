---
title: "oxigraph-optimize(1)"
name: "oxigraph-optimize"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oxigraph-optimize/"
description: "oxigraph-optimize – Optimize the database storage"
---

<p>oxigraph-optimize – Optimize the database storage</p> <h2>SYNOPSIS</h2>
<pre><code>oxigraph optimize &lt;-l|--location&gt; [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Optimize the database storage</p>
<p>Done by default in the background when serving requests. It is likely to not be useful in most of the cases except if you provide a read-only SPARQL endpoint under heavy load.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>--location</b> <i>&lt;LOCATION&gt;</i></dt> 
<dd>Directory in which Oxigraph data are persisted</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
