---
title: "thin_repair(8)"
name: "thin_repair"
section: "8"
letter: "t"
url: "/docs/linux/man/8-thin_repair/"
description: "thin_repair – repair thin provisioning binary metadata."
---

<p><b>thin_repair </b>- repair thin provisioning binary metadata. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>thin_repair [options] -i {device|file} -o {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>thin_repair</b> reads binary thin provisioning metadata created by the respective device-mapper target from one device or file, repairs it and writes it to different device or file. If written to a metadata device, the metadata can be processed by the device-mapper target.</p>
<p>This tool cannot be run on live metadata.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>-i</b>, <b>--input</b> {device|file}</b></dt> 
<dd>Input file or device with binary data.</dd> 
<dt><b><b>-o</b>, <b>--output</b> {device|file}</b></dt> 
<dd>Output file or device for binary data.</dd>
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
<p>Reads the binary thin provisioning metadata from file metadata, repairs it and writes it to logical volume /dev/vg/metadata for further processing by the respective device-mapper target:</p>

<pre>    $ thin_repair -i metadata -o /dev/vg/metadata
</pre> <h2>DIAGNOSTICS</h2>
<p><b>thin_repair</b> returns an exit code of 0 for success or 1 for error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-thin_dump/">thin_dump</a></b>(8), <b><a href="/docs/linux/man/8-thin_check/">thin_check</a></b>(8), <b><a href="/docs/linux/man/8-thin_restore/">thin_restore</a></b>(8), <b><a href="/docs/linux/man/8-thin_rmap/">thin_rmap</a></b>(8), <b><a href="/docs/linux/man/8-thin_metadata_size/">thin_metadata_size</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;, Heinz Mauelshagen &lt;HeinzM@RedHat.com&gt;</p>
