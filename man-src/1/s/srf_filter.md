---
title: "srf_filter(1)"
name: "srf_filter"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srf_filter/"
description: "srf_filter – filter SRF files for various purposes"
---

<p>srf_filter – filter SRF files for various purposes</p> <h2>SYNOPSIS</h2>
<pre><code>srf_filter [-c chunk_types] [-f read_filter] [-C] [-o] [-v] input(s) output</code></pre><h2>OPTIONS</h2>
<p><b>-c</b> chunk_types</p>
<dl> 
 
<dd>Chunk types to output given as a comma delimited list of types. The following types are allowed: &quot;ALL&quot;, &quot;BASE&quot;, &quot;CNF1&quot;, &quot;CNF4&quot; &quot;SAMP&quot;, &quot;SMP4&quot;. The default is &quot;ALL&quot;.</dd>
</dl>
<p><b>-m</b> mdata_types</p>
<dl> 
 
<dd>SAMP/SMP4 mdata types to output given as a comma delimited list of types. The following types are allowed: &quot;ALL&quot;, &quot;PROC&quot;, &quot;SLXI&quot;, &quot;SLXN&quot; &quot;0FAM&quot;, &quot;1CY3&quot;, &quot;2TXR&quot;, &quot;3CY5&quot;. The default is &quot;ALL&quot;.</dd>
</dl>
<p><b>-f</b> read_filter</p>
<dl> 
<dt>The filter to apply to reads in the archive.</dt> 
<dd>If reads match the</dd>
<dd>filter they are dumped. The filter takes the form of &lt;name&gt;=&lt;value&gt;, where &lt;name&gt; can be &quot;read&quot;, &quot;prefix&quot;, &quot;file&quot;. If the &lt;name&gt; is &quot;read&quot; the value is represents the name of a read to dump. Only the matching read will be dumped. If the &lt;name&gt; is &quot;prefix&quot; the value is represents the prefix of the name of the reads to dump. Only the matching reads will be dumped. If the &lt;name&gt; is &quot;file&quot; the value is a file name where any number of &quot;read&quot; and &quot;prefix&quot; name value pairs can be included, one per line. The default is no filter, which means all reads are dumped.</dd></dl>
<dl> 
<dt><b>-b</b></dt> 
<dd>exclude bad reads using readsFlags bitmask in data block header.</dd> 
<dt><b>-2</b> cyc</dt> 
<dd>use this option to add a Illumina-style REGN chunk.</dd> 
<dt><b>-v</b></dt> 
<dd>Print verbose messages.</dd>
</dl>
<p>Use '-' for the input or output name to read from stdin or write to stdout.</p>
