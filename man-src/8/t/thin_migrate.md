---
title: "thin_migrate(8)"
name: "thin_migrate"
section: "8"
letter: "t"
url: "/docs/linux/man/8-thin_migrate/"
description: "thin_migrate"
---

<p><b>thin_migrate</b> <b></b><b></b></p> <h2>SYNOPSIS</h2>
<pre><code>thin_migrate [options] --source-dev {device} --dest-dev {device}
thin_migrate [options] --source-dev {device} --dest-file {file}</code></pre><h2>DESCRIPTION</h2>
<p><b>thin_migrate</b> copies provisioned data blocks from a thin device to another device or file. It is designed for cloning a read-only snapshot or thin volume within a live thin-pool. A metadata snapshot is required to read the data mappings.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>--source-dev</b> {device}</b></dt> 
<dd>The input read-only thin device to copy.</dd> 
<dt><b><b>--dest-dev</b> {device}</b></dt> 
<dd>The output device as the copy destination.</dd> 
<dt><b><b>--dest-file</b> {file}</b></dt> 
<dd>The output file as the copy destination.</dd> 
<dt><b><b>-q</b>, <b>--quit</b></b></dt> 
<dd>Suppress output messages, return only exit code.</dd> 
<dt><b><b>--buffer-size-meg</b> {size}</b></dt> 
<dd>Specify the size of the data buffers, in megabytes.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Assuming that there's a thin snapshot 'vg/snap' to copy, we must first set the snapshot to read-only:</p>

<pre>    $ lvchange vg/snap --permission r
</pre><p>Next, create a metadata snapshot for running <b>thin_migrate</b>:</p>
<pre>    $ dmsetup message vg-mythinpool-tpool 0 reserve_metadata_snap
</pre><p>Once the metadata snapshot is created, copy the snapshot into another linear or thin volume. The destination volume must have the same size as the source device.</p>
<pre>    $ thin_migrate --src-device /dev/vg/snap --dest-device /dev/vg2/dest
</pre><p>Alternatively, copy the snapshot into a file. <b>thin_migrate</b> can optionally create the destination file if it is not present, or the size of the file will be truncated to match that of the source device.</p>
<pre>    $ thin_migrate --src-device /dev/vg/snap --dest-file dest.bin
</pre><p>Finally, release the metadata snapshot after <b>thin_migrate</b> finishes its job:</p>
<pre>    $ dmsetup message vg-mythinpool-tpool 0 release_metadata_snap
</pre> <h2>DIAGNOSTICS</h2>
<p><b>thin_migrate</b> returns an exit code of 0 for success or 1 for error.</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;</p>
