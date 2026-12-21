---
title: "ttyname_r(3)"
name: "ttyname_r"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttyname_r/"
description: "ttyname, ttyname_r – return name of a terminal"
---

<p>ttyname, ttyname_r – return name of a terminal</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
char *ttyname(int fd);
int ttyname_r(size_t size;
              int fd, char buf[size], size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>ttyname</b>() returns a pointer to the null-terminated pathname of the terminal device that is open on the file descriptor <i>fd</i>, or NULL on error (for example, if <i>fd</i> is not connected to a terminal). The return value may point to static data, possibly overwritten by the next call. The function <b>ttyname_r</b>() stores this pathname in the buffer <i>buf</i> of size <i>size</i>.</p> <h2>RETURN VALUE</h2>
<p>The function <b>ttyname</b>() returns a pointer to a pathname on success. On error, NULL is returned, and <i>errno</i> is set to indicate the error. The function <b>ttyname_r</b>() returns 0 on success, and an error number upon error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>Bad file descriptor.</dd> 
<dt><b>ENODEV</b></dt> 
<dd><i>fd</i> refers to a slave pseudoterminal device but the corresponding pathname could not be found (see NOTES).</dd> 
<dt><b>ENOTTY</b></dt> 
<dd><i>fd</i> does not refer to a terminal device.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>(<b>ttyname_r</b>()) <i>size</i> was too small to allow storing the pathname.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ttyname ()</td> <td>Thread safety</td> <td>MT-Unsafe race:ttyname</td> </tr> <tr> <td>ttyname_r ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.2BSD.</p> <h2>NOTES</h2>
<p>A process that keeps a file descriptor that refers to a <b><a href="/docs/linux/man/4-pts/">pts</a></b>(4) device open when switching to another mount namespace that uses a different <i>/dev/ptmx</i> instance may still accidentally find that a device path of the same name for that file descriptor exists. However, this device path refers to a different device and thus can't be used to access the device that the file descriptor refers to. Calling <b>ttyname</b>() or <b>ttyname_r</b>() on the file descriptor in the new mount namespace will cause these functions to return NULL and set <i>errno</i> to <b>ENODEV</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tty/">tty</a></b>(1), <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), <b><a href="/docs/linux/man/3-ctermid/">ctermid</a></b>(3), <b><a href="/docs/linux/man/3-isatty/">isatty</a></b>(3), <b><a href="/docs/linux/man/4-pts/">pts</a></b>(4)</p>
