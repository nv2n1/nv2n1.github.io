---

title: "fgetfilecon_raw(3)"
name: "fgetfilecon_raw"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fgetfilecon_raw/"
description: "getfilecon, fgetfilecon, lgetfilecon – get SELinux security context of a file"
---

<p>getfilecon, fgetfilecon, lgetfilecon – get SELinux security context of a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int getfilecon(const char *path, char
    **con);
int getfilecon_raw(const char *path, char
    **con);
int lgetfilecon(const char *path, char
    **con);
int lgetfilecon_raw(const char *path, char
    **con);
int fgetfilecon(int fd, char
    **con);
int fgetfilecon_raw(int fd, char
    **con);</code></pre><h2>DESCRIPTION</h2>
<p><b>getfilecon</b>() retrieves the context associated with the given path in the file system, the length of the context is returned.</p>
<p><b>lgetfilecon</b>() is identical to <b>getfilecon</b>(), except in the case of a symbolic link, where the link itself is interrogated, not the file that it refers to.</p>
<p><b>fgetfilecon</b>() is identical to <b>getfilecon</b>(), only the open file pointed to by filedes (as returned by <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) is interrogated in place of path. Since libselinux 3.4 a file opened via <i>O_PATH</i> is supported.</p>
<p><b>getfilecon_raw</b>(), <b>lgetfilecon_raw</b>() and <b>fgetfilecon_raw</b>() behave identically to their non-raw counterparts but do not perform context translation.</p>
<p>The returned context should be freed with <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3) if non-NULL.</p> <h2>RETURN VALUE</h2>
<p>On success, a positive number is returned indicating the size of the extended attribute value. On failure, -1 is returned and <i>errno</i> is set appropriately.</p>
<p>If the context does not exist, or the process has no access to this attribute, <i>errno</i> is set to <b>ENODATA</b>.</p>
<p>If extended attributes are not supported by the filesystem, or are disabled, <i>errno</i> is set to <b>ENOTSUP</b>.</p>
<p>The errors documented for the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) system call are also applicable here.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3), <b><a href="/docs/linux/man/3-setfilecon/">setfilecon</a></b>(3), <b><a href="/docs/linux/man/3-setfscreatecon/">setfscreatecon</a></b>(3)</p>
