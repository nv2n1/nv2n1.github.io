---
title: "declone(1)"
name: "declone"
section: "1"
letter: "d"
url: "/docs/linux/man/1-declone/"
description: "declone – break hardlinks"
---

<p>declone – break hardlinks</p> <h2>Syntax</h2>
<p><b>declone</b> <i>file</i>...</p> <h2>Description</h2>
<p>Breaks a hard link as created by <b><a href="/docs/linux/man/1-ln/">ln</a></b>(1) or <b><a href="/docs/linux/man/1-hardlink/">hardlink</a></b>(1). This program makes a copy of the file's contents, the ownership information and standard permissions. It does not copy ACLs or SELinux contexts.</p> <h2>Example</h2>
<pre>$ ln GNUmakefile new1
$ ln GNUmakefile new2
$ ls -li GNUmakefile new1 new2
-rw-r--r--  3 jengelh users 2687 May 27 23:11 GNUmakefile
-rw-r--r--  3 jengelh users 2687 May 27 23:11 new1
-rw-r--r--  3 jengelh users 2687 May 27 23:11 new2
$ declone new2
* new2
$ ls -li GNUmakefile new1 new2
-rw-r--r--  2 jengelh users 2687 May 27 23:11 GNUmakefile
-rw-r--r--  2 jengelh users 2687 May 27 23:11 new1
-rw-r--r--  1 jengelh users 2687 May 28 09:10 new2</pre> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
