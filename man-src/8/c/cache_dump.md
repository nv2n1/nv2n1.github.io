---
title: "cache_dump(8)"
name: "cache_dump"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cache_dump/"
description: "cache_dump – dump cache metadata from device or file to standard output."
---

<p><b>cache_dump </b>- dump cache metadata from device or file to standard output. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>cache_dump [options] {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>cache_dump</b> dumps binary cache metadata created by the device-mapper cache target on a device or file to standard output for analysis or postprocessing in XML format. XML formatted metadata can be fed into cache_restore in order to put it back onto a metadata device (to process by the device-mapper target), or file.</p>
<p>This tool cannot be run on live metadata.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>-r</b>, <b>--repair</b></b></dt> 
<dd>Repair the metadata whilst dumping it.</dd> 
<dt><b><b>-o</b> {xml file}</b></dt> 
<dd>Specify an output file for the xml, rather than printing to stdout.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Dumps the cache metadata on logical volume /dev/vg/metadata to standard output in XML format:</p>

<pre>    $ cache_dump /dev/vg/metadata
</pre><p>Dumps the cache metadata on logical volume /dev/vg/metadata whilst repairing it to standard output in XML format:</p>
<pre>    $ cache_dump --repair /dev/vg/metadata
</pre> <h2>DIAGNOSTICS</h2>
<p><b>cache_dump</b> returns an exit code of 0 for success or 1 for error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cache_check/">cache_check</a></b>(8), <b><a href="/docs/linux/man/8-cache_repair/">cache_repair</a></b>(8), <b><a href="/docs/linux/man/8-cache_restore/">cache_restore</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;, Heinz Mauelshagen &lt;HeinzM@RedHat.com&gt;</p>
