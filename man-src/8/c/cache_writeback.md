---
title: "cache_writeback(8)"
name: "cache_writeback"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cache_writeback/"
description: "cache_writeback – writeback dirty blocks to the origin device."
---

<p><b>cache_writeback </b>- writeback dirty blocks to the origin device. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>cache_writeback [options] --metadata-device {device|file} --origin-device {device|file} --fast-device {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>cache_writeback</b> is an offline tool that writes back dirty data to the data device (origin). Intended for use in recovery scenarios when the SSD is giving IO errors.</p>
<p>This tool cannot be run on a live cache.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>--metadata-device</b> {device|file}</b></dt> 
<dd>Location of cache metadata.</dd> 
<dt><b><b>--origin-device</b> {device|file}</b></dt> 
<dd>Slow device being cached.</dd> 
<dt><b><b>--fast-device</b> {device|file}</b></dt> 
<dd>Fast device containing the data that needs to be written back.</dd> 
<dt><b><b>--no-metadata-update</b></b></dt> 
<dd>Do not update the metadata to clear the dirty flags.</dd>
</dl>

<pre>    You may want to use this flag if you're decommissioning the cache.
</pre>
<dl> 
<dt><b><b>--buffer-size-meg</b> {size}</b></dt> 
<dd>Specify the size for the data cache, in megabytes.</dd>
</dl>

<pre>    Defaults to 64 MiB, a larger size may improve performance.
</pre>
<dl> 
<dt><b><b>--list-failed-blocks</b></b></dt> 
<dd>List any blocks that failed the writeback process.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cache_dump/">cache_dump</a></b>(8), <b><a href="/docs/linux/man/8-cache_check/">cache_check</a></b>(8), <b><a href="/docs/linux/man/8-cache_repair/">cache_repair</a></b>(8), <b><a href="/docs/linux/man/8-cache_restore/">cache_restore</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;</p>
