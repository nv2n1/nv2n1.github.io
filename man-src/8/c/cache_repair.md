---
title: "cache_repair(8)"
name: "cache_repair"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cache_repair/"
description: "cache_repair – repair cache binary metadata from device/file to device/file."
---

<p><b>cache_repair </b>- repair cache binary metadata from device/file to device/file. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>cache_repair [options] -i {device|file} -o {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>cache_repair</b> reads binary cache metadata created by the respective device-mapper target from one device or file, repairs it and writes it to another device or file. If written to a metadata device, the metadata can be processed by the device-mapper target.</p>
<p>This tool cannot be run on live metadata.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>-i</b>, <b>--input</b> {device|file}</b></dt> 
<dd>Input file or device containing binary metadata.</dd> 
<dt><b><b>-o</b>, <b>--output</b> {device|file}</b></dt> 
<dd>Output file or device for repaired binary metadata.</dd>
</dl>

<pre>    If a file is then it must be preallocated, and large enough to hold the
    metadata.
</pre> <h2>EXAMPLE</h2>
<p>Reads the binary cache metadata from file metadata, repairs it and writes it to logical volume /dev/vg/metadata for further processing by the respective device-mapper target:</p>

<pre>    $ cache_repair -i metadata -o /dev/vg/metadata
</pre> <h2>DIAGNOSTICS</h2>
<p><b>cache_repair</b> returns an exit code of 0 for success or 1 for error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cache_dump/">cache_dump</a></b>(8), <b><a href="/docs/linux/man/8-cache_check/">cache_check</a></b>(8), <b><a href="/docs/linux/man/8-cache_restore/">cache_restore</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;, Heinz Mauelshagen &lt;HeinzM@RedHat.com&gt;</p>
