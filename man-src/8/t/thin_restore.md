---
title: "thin_restore(8)"
name: "thin_restore"
section: "8"
letter: "t"
url: "/docs/linux/man/8-thin_restore/"
description: "thin_restore – restore thin provisioning metadata file to device or file."
---

<p><b>thin_restore </b>- restore thin provisioning metadata file to device or file. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>thin_restore [options] -i {xml file} -o {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>thin_restore</b> restores thin provisioning metadata created by the respective device-mapper target dumped into an XML formatted (see <b><a href="/docs/linux/man/8-thin_dump/">thin_dump</a></b>(8)) file, which optionally can be preprocessed before the restore to another device or file. If restored to a metadata device, the metadata can be processed by the device-mapper target.</p>
<p>This tool cannot be run on live metadata.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Suppress output messages, return only exit code.</dd> 
<dt><b><b>-i</b>, <b>--input</b> {xml file}</b></dt> 
<dd>Input file containing XML metadata.</dd> 
<dt><b><b>-o</b>, <b>--output</b> {device|file}</b></dt> 
<dd>Output file or device for restored binary metadata.</dd>
</dl>

<pre>    If a file is used for output, then it must be preallocated, and large
    enough to hold the metadata.
</pre>
<dl> 
<dt><b><b>--transaction-id</b> {natural}</b></dt> 
<dd>Override the transaction id given in the input xml.</dd> 
<dt><b><b>--data-block-size</b> {natural}</b></dt> 
<dd>Override the data block size given in the input xml.</dd> 
<dt><b><b>--nr-data-blocks</b> {natural}</b></dt> 
<dd>Override the nr data blocks given in the input xml.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Restores the XML formatted thin provisioning metadata on file metadata to logical volume /dev/vg/metadata for further processing by the respective device-mapper target:</p>

<pre>    $ thin_restore -i metadata -o /dev/vg/metadata
</pre> <h2>DIAGNOSTICS</h2>
<p><b>thin_restore</b> returns an exit code of 0 for success or 1 for error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-thin_dump/">thin_dump</a></b>(8), <b><a href="/docs/linux/man/8-thin_check/">thin_check</a></b>(8), <b><a href="/docs/linux/man/8-thin_repair/">thin_repair</a></b>(8), <b><a href="/docs/linux/man/8-thin_rmap/">thin_rmap</a></b>(8), <b><a href="/docs/linux/man/8-thin_metadata_size/">thin_metadata_size</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;, Heinz Mauelshagen &lt;HeinzM@RedHat.com&gt;</p>
