---
title: "cache_restore(8)"
name: "cache_restore"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cache_restore/"
description: "cache_restore – restore cache metadata file to device or file."
---

<p><b>cache_restore </b>- restore cache metadata file to device or file. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>cache_restore [options] -i {xml file} -o {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>cache_restore</b> restores cache metadata created by the respective device-mapper target dumped into an XML formatted (see <b><a href="/docs/linux/man/8-cache_dump/">cache_dump</a></b>(8)) file, which optionally can be preprocessed before the restore to another device or file. If restored to a metadata device, the metadata can be processed by the device-mapper target.</p>
<p>This tool cannot be run on live metadata.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Don't print any output. Check the exit code to test for success.</dd> 
<dt><b><b>-i</b>, <b>--input</b> {xml file}</b></dt> 
<dd>Input xml.</dd> 
<dt><b><b>-o</b>, <b>--output</b> {device|file}</b></dt> 
<dd>Output file or device for restored binary metadata.</dd>
</dl>

<pre>    If a file is used thin it must be preallocated, and large enough to hold
    the metadata.
</pre>
<dl> 
<dt><b><b>--metadata-version</b> {1|2}</b></dt> 
<dd>Choose a metadata version.</dd>
</dl> <h2>DEBUGGING OPTIONS</h2>
<dl> 
<dt><b><b>--debug-override-metadata-version</b> {integer}</b></dt> 
<dd>Override the version stored in the metadata.</dd> 
<dt><b><b>--omit-clean-shutdown</b></b></dt> 
<dd>Don't set the clean shutdown flag.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Restores the XML formatted cache metadata on file metadata to logical volume /dev/vg/metadata for further processing by the respective device-mapper target:</p>

<pre>    $ cache_restore -i metadata -o /dev/vg/metadata
</pre> <h2>DIAGNOSTICS</h2>
<p><b>cache_restore</b> returns an exit code of 0 for success or 1 for error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cache_dump/">cache_dump</a></b>(8), <b><a href="/docs/linux/man/8-cache_check/">cache_check</a></b>(8), <b><a href="/docs/linux/man/8-cache_repair/">cache_repair</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;, Heinz Mauelshagen &lt;HeinzM@RedHat.com&gt;</p>
