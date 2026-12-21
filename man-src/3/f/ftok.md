---

title: "ftok(3)"
name: "ftok"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ftok/"
description: "ftok – convert a pathname and a project identifier to a System V IPC key"
---

<p>ftok – convert a pathname and a project identifier to a System V IPC key</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/ipc.h&gt;
key_t ftok(const char *path, int
    proj_id);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ftok</b>() function uses the identity of the file named by the given <i>path</i> (which must refer to an existing, accessible file) and the least significant 8 bits of <i>proj_id</i> (which must be nonzero) to generate a <i>key_t</i> type System V IPC key, suitable for use with <b><a href="/docs/linux/man/2-msgget/">msgget</a></b>(2), <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), or <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2).</p>
<p>The resulting value is the same for all pathnames that name the same file, when the same value of <i>proj_id</i> is used. The value returned should be different when the (simultaneously existing) files or the project IDs differ.</p> <h2>RETURN VALUE</h2>
<p>On success, the generated <i>key_t</i> value is returned. On failure -1 is returned, with <i>errno</i> indicating the error as for the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) system call.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ftok ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>On some ancient systems, the prototype was:</p>

<pre><b>key_t ftok(char *</b><i>path</i><b>, char </b><i>proj_id</i><b>);</b>
</pre><p>Today, <i>proj_id</i> is an <i>int</i>, but still only 8 bits are used. Typical usage has an ASCII character <i>proj_id</i>, that is why the behavior is said to be undefined when <i>proj_id</i> is zero.</p>
<p>Of course, no guarantee can be given that the resulting <i>key_t</i> is unique. Typically, a best-effort attempt combines the given <i>proj_id</i> byte, the lower 16 bits of the inode number, and the lower 8 bits of the device number into a 32-bit result. Collisions may easily happen, for example between files on <i>/dev/hda1</i> and files on <i>/dev/sda1</i>.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-msgget/">msgget</a></b>(2), <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p>
