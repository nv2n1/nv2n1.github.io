---
title: "remove(3)"
name: "remove"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remove/"
description: "remove – remove a file or directory"
---

<p>remove – remove a file or directory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int remove(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p><b>remove</b>() deletes a name from the filesystem. It calls <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2) for files, and <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2) for directories.</p>
<p>If the removed name was the last link to a file and no processes have the file open, the file is deleted and the space it was using is made available for reuse.</p>
<p>If the name was the last link to a file, but any processes still have the file open, the file will remain in existence until the last file descriptor referring to it is closed.</p>
<p>If the name referred to a symbolic link, the link is removed.</p>
<p>If the name referred to a socket, FIFO, or device, the name is removed, but processes which have the object open may continue to use it.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The errors that occur are those for <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2) and <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>remove ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, 4.3BSD.</p> <h2>BUGS</h2>
<p>Infelicities in the protocol underlying NFS can cause the unexpected disappearance of files which are still being used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rm/">rm</a></b>(1), <b><a href="/docs/linux/man/1-unlink/">unlink</a></b>(1), <b><a href="/docs/linux/man/2-link/">link</a></b>(2), <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2), <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2), <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2), <b><a href="/docs/linux/man/3-mkfifo/">mkfifo</a></b>(3), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
