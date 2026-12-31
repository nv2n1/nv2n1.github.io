---
title: "era_invalidate(8)"
name: "era_invalidate"
section: "8"
letter: "e"
url: "/docs/linux/man/8-era_invalidate/"
description: "era_invalidate – Provide a list of blocks that have changed since a particular era."
---

<p><b>era_invalidate </b>- Provide a list of blocks that have changed since a particular era. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>era_invalidate [options] {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>era_invalidate</b> examines era metadata and lists blocks that may have changed since a given era.</p>
<p>This tool cannot be run on live metadata unless the <b>--metadata-snap</b> option is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>-o</b> {output file}</b></dt> 
<dd>Write output to a file rather than stdout.</dd> 
<dt><b><b>--metadata-snapshot</b></b></dt> 
<dd>Use the metadata snapshot rather than the current superblock.</dd> 
<dt><b><b>--written-since</b> {era nr}</b></dt> 
<dd>Blocks written since the given era will be listed.</dd>
</dl> <h2>EXAMPLE</h2>
<p>List the blocks that may have been written since the beginning of era 13 on the metadata device /dev/vg/metadata:</p>

<pre>    $ era_invalidate --written-since 13 /dev/vg/metadata
</pre><p>The device may not be actively used by the target when running.</p><h2>DIAGNOSTICS</h2>
<p><b>era_invalidate</b> returns an exit code of 0 for success or 1 for error (eg, metadata corruption).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-era_check/">era_check</a></b>(8), <b><a href="/docs/linux/man/8-era_dump/">era_dump</a></b>(8), <b><a href="/docs/linux/man/8-era_restore/">era_restore</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;</p>
