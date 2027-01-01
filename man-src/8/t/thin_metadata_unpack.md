---
title: "thin_metadata_unpack(8)"
name: "thin_metadata_unpack"
section: "8"
letter: "t"
url: "/docs/linux/man/8-thin_metadata_unpack/"
description: "thin_metadata_unpack – unpack thin provisioning binary metadata."
---

<p><b>thin_metadata_unpack </b>- unpack thin provisioning binary metadata. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>thin_metadata_unpack [options] -i {device|file} -o {device|file}</code></pre><h2>DESCRIPTION</h2>
<p>thin_metadata_pack and <b>thin_metadata_unpack</b> are used to compress binary metadata. Useful for support.</p>
<p><b>thin_metadata_unpack</b> expands metadata that has previously been packed with thin_metadata_pack. It outputs a binary file that the rest of the thin tools can use.</p>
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
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-thin_dump/">thin_dump</a></b>(8), <b><a href="/docs/linux/man/8-thin_check/">thin_check</a></b>(8), <b><a href="/docs/linux/man/8-thin_restore/">thin_restore</a></b>(8), <b><a href="/docs/linux/man/8-thin_rmap/">thin_rmap</a></b>(8), <b><a href="/docs/linux/man/8-thin_metadata_size/">thin_metadata_size</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;</p>
