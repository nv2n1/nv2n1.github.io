---

title: "lsetfilecon_raw(3)"
name: "lsetfilecon_raw"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lsetfilecon_raw/"
description: "setfilecon, fsetfilecon, lsetfilecon – set SELinux security context of a file"
---

<p>setfilecon, fsetfilecon, lsetfilecon – set SELinux security context of a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int setfilecon(const char *path, const char
    *con);
int setfilecon_raw(const char *path, const char
    *con);
int lsetfilecon(const char *path, const char
    *con);
int lsetfilecon_raw(const char *path, const char
    *con);
int fsetfilecon(int fd, const char
    *con);
int fsetfilecon_raw(int fd, const char
    *con);</code></pre><h2>DESCRIPTION</h2>
<p><b>setfilecon</b>() sets the security context of the file system object.</p>
<p><b>lsetfilecon</b>() is identical to setfilecon, except in the case of a symbolic link, where the link itself has it's context set, not the file that it refers to.</p>
<p><b>fsetfilecon</b>() is identical to setfilecon, only the open file pointed to by filedes (as returned by <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) has it's context set in place of path. Since libselinux 3.4 a file opened via <i>O_PATH</i> is supported.</p>
<p><b>setfilecon_raw</b>(), <b>lsetfilecon_raw</b>(), and <b>fsetfilecon_raw</b>() behave identically to their non-raw counterparts but do not perform context translation.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On failure, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<p>If there is insufficient space remaining to store the extended attribute, <i>errno</i> is set to either <b>ENOSPC</b>, or <b>EDQUOT</b> if quota enforcement was the cause.</p>
<p>If extended attributes are not supported by the filesystem, or are disabled, <i>errno</i> is set to <b>ENOTSUP</b>.</p>
<p>The errors documented for the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) system call are also applicable here.</p> <h2>SEE ALSO</h2>
<p><b>selinux</b>(3), <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3), <b><a href="/docs/linux/man/3-getfilecon/">getfilecon</a></b>(3), <b><a href="/docs/linux/man/3-setfscreatecon/">setfscreatecon</a></b>(3)</p>
