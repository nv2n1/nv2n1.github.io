---
title: "hfsplus(7)"
name: "hfsplus"
section: "7"
letter: "h"
url: "/docs/linux/man/7-hfsplus/"
description: "hfsplus – a set of tools to access HFS+ file systems"
---

<p>hfsplus – a set of tools to access HFS+ file systems</p> <h2>Description</h2>
<p>HFS+, also known as the Macintosh Extended Format, was introduced by Apple Computer in 1998 with the release of MacOS 8.1. It contains many improvements over the old HFS file system, most notably the ability to allocate up to 2^64 blocks, resulting in much more efficient storage of many small files on large disks.</p>

<p>The <b>hfsplus</b> collection allows one to access volumes formatted with the HFS+ file system from <b>Debian GNU/Linux</b> and related operating systems. The collection contains tools to mount and unmount HFS+ volumes, to change and list directories, and to copy files to and from HFS+ volumes.</p>

<p>Note that unlike its cousin, the <b>hfsutils</b> collection used for accessing HFS file systems, <b>hfsplus</b> does not use the Macintosh pathname syntax with &quot;:&quot; as delimiter. Instead, it mimics the unix notation, delimiting the names of volumes, directories and files in a path with &quot;/&quot;, and also understands &quot;.&quot; and &quot;..&quot; to some extent.</p>
 <h2>See also</h2>
<p><a href="/docs/linux/man/1-hpmount/">hpmount</a>(1), <a href="/docs/linux/man/1-hpls/">hpls</a>(1), <a href="/docs/linux/man/1-hpcd/">hpcd</a>(1), <a href="/docs/linux/man/1-hppwd/">hppwd</a>(1), <a href="/docs/linux/man/1-hpcopy/">hpcopy</a>(1), <a href="/docs/linux/man/1-hprm/">hprm</a>(1), <a href="/docs/linux/man/1-hpmkdir/">hpmkdir</a>(1), <a href="/docs/linux/man/1-hpumount/">hpumount</a>(1), <a href="/docs/linux/man/1-hpfsck/">hpfsck</a>(1).</p>
 <h2>Author</h2>
<p>This manual page was written by Jens Schmalzing &lt;jensen@debian.org&gt; for <b>Debian GNU/Linux</b> using the manual page by Klaus Halfmann &lt;halfmann@libra.de&gt; that comes with the source code and documentation from the <b>Tech Info</b> <b>Library</b>.</p>
