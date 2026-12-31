---
title: "era_restore(8)"
name: "era_restore"
section: "8"
letter: "e"
url: "/docs/linux/man/8-era_restore/"
description: "era_restore – restore era metadata file to device or file."
---

<p><b>era_restore </b>- restore era metadata file to device or file. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>era_restore [options] -i {xml file} -o {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>era_restore</b> restores era metadata created by the respective device-mapper target dumped into an XML formatted (see <b><a href="/docs/linux/man/8-era_dump/">era_dump</a></b>(8)) file, which optionally can be preprocessed before the restore to another device or file. If restored to a metadata device, the metadata can be processed by the device-mapper target.</p>
<p>This tool cannot be run on live metadata.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Don't print any output. Check the exit code to test for success.</dd> 
<dt><b><b>-i</b>, <b>--input</b> {xml file}</b></dt> 
<dd>Specify input file containing xml metadata.</dd> 
<dt><b><b>-o</b>, <b>--output</b> {device|file}</b></dt> 
<dd>Output device or file for restored binary metadata.</dd>
</dl>

<pre>    If a file is used, then it must be preallocated, and large enough to hold
    the metadata.
</pre> <h2>EXAMPLE</h2>
<p>Restores the XML formatted era metadata on file metadata to logical volume /dev/vg/metadata for further processing by the respective device-mapper target:</p>

<pre>    $ era_restore -i metadata -o /dev/vg/metadata
</pre> <h2>DIAGNOSTICS</h2>
<p><b>era_restore</b> returns an exit code of 0 for success or 1 for error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-era_dump/">era_dump</a></b>(8), <b><a href="/docs/linux/man/8-era_check/">era_check</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;, Heinz Mauelshagen &lt;HeinzM@RedHat.com&gt;</p>
