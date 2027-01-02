---
title: "srf_dump_all(1)"
name: "srf_dump_all"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srf_dump_all/"
description: "srf_dump_all – dump data of SRF files"
---

<p>srf_dump_all – dump data of SRF files</p> <h2>SYNOPSIS</h2>
<pre><code>srf_dump_all [-c chunk_types] [-d destination_types] [-f read_filter] [-n] [-o] [-t type_of_output] archive_name</code></pre><h2>OPTIONS</h2>
<p><b>-c</b> chunk_types</p>
<dl> 
 
<dd>Chunk types to output given as a comma delimited list of types. The following types are allowed: &quot;all&quot;, &quot;seq&quot;, &quot;prb&quot;, &quot;int&quot;, &quot;nse&quot;, &quot;sig2&quot;. The default is &quot;all&quot;.</dd>
</dl>
<p><b>-d</b> destination_types</p>
<dl> 
 
<dd>Distinations to output to. The following types are allowed: &quot;console&quot;, &quot;file&quot;, &quot;none&quot;. The default is &quot;console&quot;. Console and file can be together, but none is exclusive.</dd>
</dl>
<p><b>-f</b> read_filter</p>
<dl> 
<dt>The filter to apply to reads in the archive.</dt> 
<dd>If reads match the</dd>
<dd>filter they are dumped. The filter takes the form of &lt;name&gt;=&lt;value&gt;, where &lt;name&gt; can be &quot;read&quot;, &quot;prefix&quot;, &quot;file&quot;. If the &lt;name&gt; is &quot;read&quot; the value is represents the name of a read to dump. Only the matching read will be dumped. If the &lt;name&gt; is &quot;prefix&quot; the value is represents the prefix of the name of the reads to dump. Only the matching reads will be dumped. If the &lt;name&gt; is &quot;file&quot; the value is a file name where any number of &quot;read&quot; and &quot;prefix&quot; name value pairs can be included, one per line. The default is no filter, which means all reads are dumped.</dd></dl>
<dl> 
<dt><b>-n</b></dt> 
<dd>Output the total number of reads at the bottom.</dd> 
<dt><b>-o</b></dt> 
<dd>Output the total number of reads only. Nothing else is output.</dd>
</dl>
<p><b>-t</b> type_of_output</p>
<dl> 
<dt>Type of output.</dt> 
<dd>Only one value allowed.</dd>
<dd>Currently &quot;text&quot; and &quot;solexa&quot; is supported. The default is &quot;text&quot;.</dd></dl>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print verbose messages.</dd>
</dl>
