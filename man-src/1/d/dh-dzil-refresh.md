---
title: "dh-dzil-refresh(1)"
name: "dh-dzil-refresh"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh-dzil-refresh/"
description: "dh-dzil-refresh – runs \"dh-make-perl refresh\" in dzil's build directory"
---

<p>dh-dzil-refresh – runs &quot;dh-make-perl refresh&quot; in dzil's build directory</p> <h2>SYNOPSIS</h2>
<pre><code>  dh-dzil-refresh
  dh-dzil-refresh [-w|--wrap-and-sort] [-c|--clean-backup-files]
  dh-dzil-refresh [-a|--wrap-and-sort-always] [-c|--clean-backup-files]
  dh-dzil-refresh [-h|--help]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>&quot;-w&quot;, &quot;--wrap-and-sort&quot;</dt> 
<dd>Run &quot;wrap-and-sort&quot; after &quot;dh-make-perl refresh&quot;.</dd> 
<dt>&quot;-a&quot;, &quot;--wrap-and-sort-always&quot;</dt> 
<dd>Run &quot;wrap-and-sort -a&quot; after &quot;dh-make-perl refresh&quot;.</dd> 
<dt>&quot;-c&quot;, &quot;--clean-backup-files&quot;</dt> 
<dd>Clean up &quot;*.bak&quot; backup files created by &quot;dh-make-perl refresh&quot;.</dd>
</dl> <h2>COMMAND SPELLING</h2>
<p>In comparison to dh_dzil_build and dh_dzil_clean, the command name is spelled with dash instead of underscores as it's not a debhelper plugin and only those should start with &quot;dh_&quot;. The only exemption is &quot;dh_make&quot; -- for historical reasons. Note that even &quot;dh-make-perl&quot; is spelled with dashes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b>dh-dist-zilla</b>(7), <b>dh-make-perl</b>(1), <b><a href="/docs/linux/man/1-wrap-and-sort/">wrap-and-sort</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Elmar Heeb &lt;elmar@heebs.ch&gt; and Axel Beckert &lt;abe@debian.org&gt;</p>
