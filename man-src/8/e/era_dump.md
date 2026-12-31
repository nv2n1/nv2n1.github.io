---
title: "era_dump(8)"
name: "era_dump"
section: "8"
letter: "e"
url: "/docs/linux/man/8-era_dump/"
description: "era_dump – dump era metadata from device or file to standard output."
---

<p><b>era_dump </b>- dump era metadata from device or file to standard output. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>era_dump [options] {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>era_dump</b> dumps binary era metadata created by the device-mapper era target on a device or file to standard output for analysis or postprocessing in XML format. XML formatted metadata can be fed into era_restore (see <b><a href="/docs/linux/man/8-era_restore/">era_restore</a></b>(8)) in order to put it back onto a metadata device (to process by the device-mapper target) or file.</p>
<p>This tool cannot be run on live metadata.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>--repair</b></b></dt> 
<dd>Repair the metadata whilst dumping it.</dd> 
<dt><b><b>--logical</b></b></dt> 
<dd>Fold any unprocessed write sets into the final era array.</dd>
</dl>

<pre>    You probably want to do this if you're intending to process the results as
    it simplifies the XML.
</pre>
<dl> 
<dt><b><b>-o</b> {xml file}</b></dt> 
<dd>Specify a file for the output rather than writing to stdout.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Dumps era metadata on logical volume /dev/vg/metadata to standard output in XML format:</p>

<pre>    $ era_dump /dev/vg/metadata
</pre> <h2>DIAGNOSTICS</h2>
<p><b>era_dump</b> returns an exit code of 0 for success or 1 for error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-era_check/">era_check</a></b>(8), <b><a href="/docs/linux/man/8-era_restore/">era_restore</a></b>(8), <b><a href="/docs/linux/man/8-era_invalidate/">era_invalidate</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;</p>
