---
title: "thin_ls(8)"
name: "thin_ls"
section: "8"
letter: "t"
url: "/docs/linux/man/8-thin_ls/"
description: "thin_ls – List thin volumes within a pool."
---

<p><b>thin_ls </b>- List thin volumes within a pool. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>thin_ls [options] {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>thin_ls</b> displays information about thin volumes in a pool. Pass the metadata device on the command line, not the pool device.</p>
<p>This tool cannot be run on live metadata unless the <b>--metadata-snap</b> option is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>-o</b>, <b>--format</b></b></dt> 
<dd>Give a comma separated list of fields to be output.</dd>
</dl>

<pre>    Valid fields are:
      DEV, MAPPED_BLOCKS, EXCLUSIVE_BLOCKS, SHARED_BLOCKS, HIGHEST_BLOCK,
      MAPPED_SECTORS, EXCLUSIVE_SECTORS, SHARED_SECTORS, HIGHEST_SECTOR,
      MAPPED_BYTES, EXCLUSIVE_BYTES, SHARED_BYTES, HIGHEST_BYTE, MAPPED,
      EXCLUSIVE, SHARED, HIGHEST_MAPPED, TRANSACTION, CREATE_TIME, SNAP_TIME
</pre>
<dl> 
<dt><b><b>--no-headers</b></b></dt> 
<dd>Don't output headers.</dd> 
<dt><b><b>-m</b>, <b>--metadata-snap</b></b></dt> 
<dd>Use metadata snapshot.</dd>
</dl>

<pre>    If you want to get information out of a live pool then you will need to
    take a metadata snapshot and use this switch.
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-thin_dump/">thin_dump</a></b>(8), <b><a href="/docs/linux/man/8-thin_repair/">thin_repair</a></b>(8), <b><a href="/docs/linux/man/8-thin_restore/">thin_restore</a></b>(8), <b><a href="/docs/linux/man/8-thin_rmap/">thin_rmap</a></b>(8), <b><a href="/docs/linux/man/8-thin_trim/">thin_trim</a></b>(8), <b><a href="/docs/linux/man/8-thin_metadata_size/">thin_metadata_size</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;</p>
