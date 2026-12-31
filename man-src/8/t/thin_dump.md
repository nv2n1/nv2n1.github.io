---
title: "thin_dump(8)"
name: "thin_dump"
section: "8"
letter: "t"
url: "/docs/linux/man/8-thin_dump/"
description: "thin_dump – dump thin provisioning metadata from device or file to standard output."
---

<p><b>thin_dump </b>- dump thin provisioning metadata from device or file to standard output. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>thin_dump [options] {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>thin_dump</b> dumps binary thin provisioning metadata (optionally from alternate block; see option <b>--metadata-snap</b>) created by the device-mapper thin provisioning target on a device or file to standard output for analysis or postprocessing in either XML or human readable format. XML formatted metadata can be fed into thin_restore (see <b><a href="/docs/linux/man/8-thin_restore/">thin_restore</a></b>(8)) in order to put it back onto a metadata device (to process by the device-mapper target) or file.</p>
<p>This tool cannot be run on live metadata unless the <b>--metadata-snap</b> option is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>-f</b>, <b>--format</b> {xml|human_readable}</b></dt> 
<dd>Choose output format.</dd> 
<dt><b><b>-r</b>, <b>--repair</b></b></dt> 
<dd>Repair the metadata whilst dumping it.</dd> 
<dt><b><b>-m</b>, <b>--metadata-snap</b>[=&lt;block nr&gt;]</b></dt> 
<dd>Dump metadata snapshot.</dd>
</dl>

<pre>    If block is not provided, access the default metadata snapshot created by
    the thin provisioning device-mapper target, else try the one at block nr.
    See the thin provisioning target documentation on how to create or release
    a metadata snapshot and retrieve the block number from the kernel.
</pre>
<dl> 
<dt><b><b>--dev-id</b> {natural}</b></dt> 
<dd>Dump the specified device.</dd>
</dl>

<pre>    This option may be specified multiple times to select more than one thin
    device.
</pre>
<dl> 
<dt><b><b>--transaction-id</b> {natural}</b></dt> 
<dd>Override the transaction id given in the input xml.</dd> 
<dt><b><b>--data-block-size</b> {sectors}</b></dt> 
<dd>Override the data block size given in the input xml.</dd> 
<dt><b><b>--nr-data-blocks</b> {natural}</b></dt> 
<dd>Override the nr data blocks given in the input xml.</dd> 
<dt><b><b>--skip-mappings</b></b></dt> 
<dd>Do not dump the mappings.</dd> 
<dt><b><b>-o</b> {xml file}</b></dt> 
<dd>Specify a file for the output rather than writing to stdout.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Dumps the thin provisioning metadata on logical volume /dev/vg/metadata to standard output in human readable format:</p>

<pre>    $ thin_dump -f human_readable /dev/vg/metadata
</pre><p>Dumps the thin provisioning metadata on logical volume /dev/vg/metadata to standard output in XML format:</p>
<pre>    $ thin_dump /dev/vg/metadata
</pre><p>Dumps the thin provisioning metadata snapshot on logical volume /dev/vg/metadata to standard output in human readable format (not processable by <b><a href="/docs/linux/man/8-thin_restore/">thin_restore</a></b>(8)):</p>
<pre>    $ thin_dump --format human_readable --metadata-snap /dev/vg/metadata
</pre> <h2>DIAGNOSTICS</h2>
<p><b>thin_dump</b> returns an exit code of 0 for success or 1 for error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-thin_check/">thin_check</a></b>(8), <b><a href="/docs/linux/man/8-thin_repair/">thin_repair</a></b>(8), <b><a href="/docs/linux/man/8-thin_restore/">thin_restore</a></b>(8), <b><a href="/docs/linux/man/8-thin_rmap/">thin_rmap</a></b>(8), <b><a href="/docs/linux/man/8-thin_metadata_size/">thin_metadata_size</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;, Heinz Mauelshagen &lt;HeinzM@RedHat.com&gt;</p>
