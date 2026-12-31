---

title: "hprm(1)"
name: "hprm"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hprm/"
description: "hprm – remove a file or directory on an HFS+ volume"
---

<p>hprm – remove a file or directory on an HFS+ volume</p> <h2>SYNOPSIS</h2>
<pre><code>hprm [-R] [-f] hfs-path</code></pre><h2>Description</h2>
<p><b>hprm</b> removes the file or directory specified by <b>hfs-path</b>. Since write access to HFS+ volumes is still experimental, the program prints a warning message and prompts the user before writing anything to the file system.</p>

<p><b>hprm</b> accepts the following options:</p>

<dl> 
<dt><b>-R</b></dt> 
<dd>recursively remove the contents of a directory.  </dd> 
<dt><b>-f</b></dt> 
<dd>one day, this option will probably disable prompting. For the time being, prompting is always enabled.  </dd>
</dl> <h2>See also</h2>
<p><a href="/docs/linux/man/7-hfsplus/">hfsplus</a>(7), <a href="/docs/linux/man/1-hpmount/">hpmount</a>(1), <a href="/docs/linux/man/1-hpls/">hpls</a>(1), <a href="/docs/linux/man/1-hppwd/">hppwd</a>(1), <a href="/docs/linux/man/1-hpmkdir/">hpmkdir</a>(1), <a href="/docs/linux/man/1-hpcd/">hpcd</a>(1), <a href="/docs/linux/man/1-hpcopy/">hpcopy</a>(1), <a href="/docs/linux/man/1-hpumount/">hpumount</a>(1), <a href="/docs/linux/man/1-hpfsck/">hpfsck</a>(1).</p>
 <h2>Author</h2>
<p>This manual page was written by Jens Schmalzing &lt;jensen@debian.org&gt; for <b>Debian GNU/Linux</b> using the manual page by Klaus Halfmann &lt;halfmann@libra.de&gt; that comes with the source code and documentation from the <b>Tech Info</b> <b>Library</b>.</p>
