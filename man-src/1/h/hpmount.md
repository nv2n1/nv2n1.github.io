---

title: "hpmount(1)"
name: "hpmount"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hpmount/"
description: "hpmount – change directory on an HFS+ volume"
---

<p>hpmount – change directory on an HFS+ volume</p> <h2>SYNOPSIS</h2>
<pre><code>hpmount [-r] [-pn] source-path</code></pre><h2>Description</h2>
<p><b>hpmount</b> introduces a new HFS+ volume. The source path may specify a block device or a regular file containing an HFS+ volume image. Furthermore, <b>hpmount</b> creates the file <b>.hfsplusvolume</b> in the user's home directory, where the source path and the catalogue ID of the current working directory are stored.</p>

<p><b>hpmount</b> accepts the following options:</p>

<dl> 
<dt><b>-r</b></dt> 
<dd>mount the volume read-only. The default is to allow write-access.  </dd> 
<dt><b>-p</b><i>n</i></dt> 
<dd>mount partition number <b>n</b>. The default is to mount the first partition that looks like it contains an HFS+ volume.  </dd>
</dl> <h2>See also</h2>
<p><a href="/docs/linux/man/7-hfsplus/">hfsplus</a>(7), <a href="/docs/linux/man/1-hpls/">hpls</a>(1), <a href="/docs/linux/man/1-hpcd/">hpcd</a>(1), <a href="/docs/linux/man/1-hppwd/">hppwd</a>(1), <a href="/docs/linux/man/1-hpcopy/">hpcopy</a>(1), <a href="/docs/linux/man/1-hprm/">hprm</a>(1), <a href="/docs/linux/man/1-hpmkdir/">hpmkdir</a>(1), <a href="/docs/linux/man/1-hpumount/">hpumount</a>(1), <a href="/docs/linux/man/1-hpfsck/">hpfsck</a>(1).</p>
 <h2>Author</h2>
<p>This manual page was written by Jens Schmalzing &lt;jensen@debian.org&gt; for <b>Debian GNU/Linux</b> using the manual page by Klaus Halfmann &lt;halfmann@libra.de&gt; that comes with the source code and documentation from the <b>Tech Info</b> <b>Library</b>.</p>
