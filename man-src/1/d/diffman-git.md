---
title: "diffman-git(1)"
name: "diffman-git"
section: "1"
letter: "d"
url: "/docs/linux/man/1-diffman-git/"
description: "diffman-git – compare changes to manual pages line by line"
---

<p>diffman-git – compare changes to manual pages line by line</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>diffman-git</code></td> <td>[<i>diff-options</i> ...] [[<i>base-commit</i>] <i>commit</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>diffman-git</b> command formats a manual page at two <b><a href="/docs/linux/man/1-git/">git</a></b>(1) commits, and then runs <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) on the formatted outputs.</p>
<p>If the <i>commit</i> is not specified, it diffs the working directory against HEAD.</p>
<p>If the <i>base-commit</i> is not specified, the comparison is done against the previous commit.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>Report when two files are the same.</dd> 
<dt><b>-U</b><i>n</i></dt> 
<dd>output <i>n</i> (default 3) lines of unified context.</dd> 
<dt><b>-w</b></dt> 
<dd>Ignore all white space.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/1-man/">man</a></b>(1).</p> <h2>EXAMPLES</h2>
<pre>$ <b>MAN_KEEP_FORMATTING= diffman-git 437e4afec6ca | less -R</b>;
--- 437e4afec6ca^:man/man3/sem_open.3
+++ 437e4afec6ca:man/man3/sem_open.3
@@ -14,3 +14,2 @@
-     sem_t *sem_open(const char *name, int oflag);
-     sem_t *sem_open(const char *name, int oflag,
-                     mode_t mode, unsigned int value);
+     sem_t *sem_open(const char *name, int oflag, ...
+                     /* mode_t mode, unsigned int value */ );
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1)</p>
