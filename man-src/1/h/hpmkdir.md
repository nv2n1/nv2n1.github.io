---

title: "hpmkdir(1)"
name: "hpmkdir"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hpmkdir/"
description: "hpmkdir – create a directory on an HFS+ volume"
---

<p>hpmkdir – create a directory on an HFS+ volume</p> <h2>SYNOPSIS</h2>
<pre><code>hpmkdir hfs-path</code></pre><h2>Description</h2>
<p><b>hpmkdir</b> creates a new directory under the current working directory on the previously mounted HFS+ volume. Since write access to HFS+ volumes is still experimental, the program prints a warning message and prompts the user before writing anything to the file system.</p>
 <h2>See also</h2>
<p><a href="/docs/linux/man/7-hfsplus/">hfsplus</a>(7), <a href="/docs/linux/man/1-hpmount/">hpmount</a>(1), <a href="/docs/linux/man/1-hpls/">hpls</a>(1), <a href="/docs/linux/man/1-hppwd/">hppwd</a>(1), <a href="/docs/linux/man/1-hprm/">hprm</a>(1), <a href="/docs/linux/man/1-hpcd/">hpcd</a>(1), <a href="/docs/linux/man/1-hpcopy/">hpcopy</a>(1), <a href="/docs/linux/man/1-hpumount/">hpumount</a>(1), <a href="/docs/linux/man/1-hpfsck/">hpfsck</a>(1).</p>
 <h2>Author</h2>
<p>This manual page was written by Jens Schmalzing &lt;jensen@debian.org&gt; for <b>Debian GNU/Linux</b> using the manual page by Klaus Halfmann &lt;halfmann@libra.de&gt; that comes with the source code and documentation from the <b>Tech Info</b> <b>Library</b>.</p>
