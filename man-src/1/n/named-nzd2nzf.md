---
title: "named-nzd2nzf(1)"
name: "named-nzd2nzf"
section: "1"
letter: "n"
url: "/docs/linux/man/1-named-nzd2nzf/"
description: "named-nzd2nzf – convert an NZD database to NZF text format"
---

<p>named-nzd2nzf – convert an NZD database to NZF text format</p> <h2>SYNOPSIS</h2>
<pre><code>named-nzd2nzf {filename}</code></pre><h2>DESCRIPTION</h2>
<p><b>named-nzd2nzf</b> converts an NZD database to NZF format and prints it to standard output. This can be used to review the configuration of zones that were added to <b>named</b> via <b>rndc addzone</b>. It can also be used to restore the old file format when rolling back from a newer version of BIND to an older version.</p> <h2>ARGUMENTS</h2> <dl> 
<dt><b>filename</b></dt> 
<dd>This is the name of the <b>.nzd</b> file whose contents should be printed.</dd>
</dl><h2>SEE ALSO</h2>
<p>BIND 9 Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
