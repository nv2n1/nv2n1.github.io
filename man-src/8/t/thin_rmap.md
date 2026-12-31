---
title: "thin_rmap(8)"
name: "thin_rmap"
section: "8"
letter: "t"
url: "/docs/linux/man/8-thin_rmap/"
description: "thin_rmap – output reverse map of a thin provisioned region of blocks from metadata device or file."
---

<p><b>thin_rmap </b>- output reverse map of a thin provisioned region of blocks from <b>metadata device or file.</b> <b></b><b></b></p> <h2>SYNOPSIS</h2>
<pre><code>thin_rmap [options] {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>thin_rmap</b> outputs the reverse mapping stored in the metadata on a device or file between a region of thin provisioned pool blocks and the associated thin provisioned devices.</p>
<p>This tool cannot be run on live metadata.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>--region</b> {block range}</b></dt> 
<dd>Specify range of blocks on the data device.</dd>
</dl>

<pre>    At least one region must be specified.  Multiple regions may be specified.
    The range takes the format &lt;begin&gt;..&lt;one past the end&gt;.  For example,
    &quot;5..45&quot; specifies data blocks 5 to 44 inclusive, but not 45.
</pre> <h2>EXAMPLES</h2>
<p>$ <b>thin_rmap</b> <b>--region</b> 5..45 /dev/pool-metadata</p> <h2>DIAGNOSTICS</h2>
<p><b>thin_rmap</b> returns an exit code of 0 for success or 1 for error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-thin_check/">thin_check</a></b>(8), <b><a href="/docs/linux/man/8-thin_dump/">thin_dump</a></b>(8), <b><a href="/docs/linux/man/8-thin_repair/">thin_repair</a></b>(8), <b><a href="/docs/linux/man/8-thin_restore/">thin_restore</a></b>(8), <b><a href="/docs/linux/man/8-thin_metadata_size/">thin_metadata_size</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;, Heinz Mauelshagen &lt;HeinzM@RedHat.com&gt;</p>
