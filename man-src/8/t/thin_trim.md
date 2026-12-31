---
title: "thin_trim(8)"
name: "thin_trim"
section: "8"
letter: "t"
url: "/docs/linux/man/8-thin_trim/"
description: "thin_trim – Issue discard requests for free pool space (offline tool)."
---

<p><b>thin_trim </b>- Issue discard requests for free pool space (offline tool). <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>thin_trim [options] --metadata-dev {device|file} --data-dev {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>thin_trim</b> sends discard requests to the pool device for unprovisioned areas.</p>
<p>This tool cannot be run on live metadata.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-thin_dump/">thin_dump</a></b>(8), <b><a href="/docs/linux/man/8-thin_repair/">thin_repair</a></b>(8), <b><a href="/docs/linux/man/8-thin_restore/">thin_restore</a></b>(8), <b><a href="/docs/linux/man/8-thin_rmap/">thin_rmap</a></b>(8), <b><a href="/docs/linux/man/8-thin_metadata_size/">thin_metadata_size</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;</p>
