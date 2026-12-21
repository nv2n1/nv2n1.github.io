---

title: "euidaccess(3)"
name: "euidaccess"
section: "3"
letter: "e"
url: "/docs/linux/man/3-euidaccess/"
description: "euidaccess, eaccess – check effective user's permissions for a file"
---

<p>euidaccess, eaccess – check effective user's permissions for a file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;unistd.h&gt;
int euidaccess(const char *path, int mode);
int eaccess(const char *path, int mode);</code></pre><h2>DESCRIPTION</h2>
<p>Like <b><a href="/docs/linux/man/2-access/">access</a></b>(2), <b>euidaccess</b>() checks permissions and existence of the file identified by its argument <i>path</i>. However, whereas <b><a href="/docs/linux/man/2-access/">access</a></b>(2) performs checks using the real user and group identifiers of the process, <b>euidaccess</b>() uses the effective identifiers.</p>
<p><i>mode</i> is a mask consisting of one or more of <b>R_OK</b>, <b>W_OK</b>, <b>X_OK</b>, and <b>F_OK</b>, with the same meanings as for <b><a href="/docs/linux/man/2-access/">access</a></b>(2).</p>
<p><b>eaccess</b>() is a synonym for <b>euidaccess</b>(), provided for compatibility with some other systems.</p> <h2>RETURN VALUE</h2>
<p>On success (all requested permissions granted), zero is returned. On error (at least one bit in <i>mode</i> asked for a permission that is denied, or some other error occurred), -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>As for <b><a href="/docs/linux/man/2-access/">access</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>euidaccess (), eaccess ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>Some other systems have an <b>eaccess</b>() function.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>eaccess</b>()</dt> 
<dd>glibc 2.4.</dd>
</dl> <h2>NOTES</h2>
<p><i>Warning</i>: Using this function to check a process's permissions on a file before performing some operation based on that information leads to race conditions: the file permissions may change between the two steps. Generally, it is safer just to attempt the desired operation and handle any permission error that occurs.</p>
<p>This function always dereferences symbolic links. If you need to check the permissions on a symbolic link, use <b><a href="/docs/linux/man/2-faccessat/">faccessat</a></b>(2) with the flags <b>AT_EACCESS</b> and <b>AT_SYMLINK_NOFOLLOW</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-access/">access</a></b>(2), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b><a href="/docs/linux/man/2-faccessat/">faccessat</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-setgid/">setgid</a></b>(2), <b><a href="/docs/linux/man/2-setuid/">setuid</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7)</p>
