---
title: "thin_delta(8)"
name: "thin_delta"
section: "8"
letter: "t"
url: "/docs/linux/man/8-thin_delta/"
description: "thin_delta – Print the differences in the mappings between two thin devices."
---

<p><b>thin_delta </b>- Print the differences in the mappings between two thin devices. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>thin_delta [options] {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>thin_delta</b> allows you to compare the mappings in two thin volumes (snapshots allow common blocks between thin volumes).</p>
<p>This tool cannot be run on live metadata unless the <b>--metadata-snap</b> option is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--thin1</b>, <b>--snap1</b> {natural}</b></dt> 
<dd>The numeric identifier for the first thin volume to diff.</dd> 
<dt><b><b>--thin2</b>, <b>--snap2</b> {natural}</b></dt> 
<dd>The numeric identifier for the second thin volume to diff.</dd> 
<dt><b><b>--metadata-snap</b> [block nr]</b></dt> 
<dd>Use a metadata snapshot.</dd>
</dl>

<pre>    If you want to get information out of a live pool then you will need to
    take a metadata snapshot and use this switch.  In order for the information
    to be meaningful, you need to ensure the thin volumes you're examining are
    not changing (ie, do not activate those thins).
</pre>
<dl> 
<dt><b><b>--verbose</b></b></dt> 
<dd>Provide extra information on the mappings.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-thin_dump/">thin_dump</a></b>(8), <b><a href="/docs/linux/man/8-thin_repair/">thin_repair</a></b>(8), <b><a href="/docs/linux/man/8-thin_restore/">thin_restore</a></b>(8), <b><a href="/docs/linux/man/8-thin_rmap/">thin_rmap</a></b>(8), <b><a href="/docs/linux/man/8-thin_metadata_size/">thin_metadata_size</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;, Heinz Mauelshagen &lt;heinzm@redhat.com&gt;</p>
