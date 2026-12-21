---
title: "realpath(3)"
name: "realpath"
section: "3"
letter: "r"
url: "/docs/linux/man/3-realpath/"
description: "realpath – return the canonicalized absolute pathname"
---

<p>realpath – return the canonicalized absolute pathname</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;limits.h&gt;
#include &lt;stdlib.h&gt;
char *realpath(const char *restrict path,
               char *restrict resolved_path);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>realpath():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>realpath</b>() expands all symbolic links and resolves references to <i>/./</i>, <i>/../</i> and extra '/' characters in the null-terminated string named by <i>path</i> to produce a canonicalized absolute pathname. The resulting pathname is stored as a null-terminated string, up to a maximum of <b>PATH_MAX</b> bytes, in the buffer pointed to by <i>resolved_path</i>. The resulting path will have no symbolic link, <i>/./</i> or <i>/../</i> components.</p>
<p>If <i>resolved_path</i> is specified as NULL, then <b>realpath</b>() uses <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) to allocate a buffer of up to <b>PATH_MAX</b> bytes to hold the resolved pathname, and returns a pointer to this buffer. The caller should deallocate this buffer using <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>If there is no error, <b>realpath</b>() returns a pointer to the <i>resolved_path</i>.</p>
<p>Otherwise, it returns NULL, the contents of the array <i>resolved_path</i> are undefined, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Read or search permission was denied for a component of the path prefix.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>path</i> is NULL. (Before glibc 2.3, this error is also returned if <i>resolved_path</i> is NULL.)</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from the filesystem.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>A component of a pathname exceeded <b>NAME_MAX</b> characters, or an entire pathname exceeded <b>PATH_MAX</b> characters.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The named file does not exist.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix is not a directory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>realpath ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2> <h3>GNU extensions</h3>
<p>If the call fails with either <b>EACCES</b> or <b>ENOENT</b> and <i>resolved_path</i> is not NULL, then the prefix of <i>path</i> that is not readable or does not exist is returned in <i>resolved_path</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>4.4BSD, POSIX.1-2001, Solaris.</p>
<p>POSIX.1-2001 says that the behavior if <i>resolved_path</i> is NULL is implementation-defined. POSIX.1-2008 specifies the behavior described in this page.</p>
<p>In 4.4BSD and Solaris, the limit on the pathname length is <b>MAXPATHLEN</b> (found in <i>&lt;sys/param.h&gt;</i>). SUSv2 prescribes <b>PATH_MAX</b> and <b>NAME_MAX</b>, as found in <i>&lt;limits.h&gt;</i> or provided by the <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3) function. A typical source fragment would be</p>

<pre>#ifdef PATH_MAX
  path_max = PATH_MAX;
#else
  path_max = pathconf(path, _PC_PATH_MAX);
  if (path_max &lt;= 0)
    path_max = 4096;
#endif
</pre><p>(But see the BUGS section.)</p> <h2>BUGS</h2>
<p>The POSIX.1-2001 standard version of this function is broken by design, since it is impossible to determine a suitable size for the output buffer, <i>resolved_path</i>. According to POSIX.1-2001 a buffer of size <b>PATH_MAX</b> suffices, but <b>PATH_MAX</b> need not be a defined constant, and may have to be obtained using <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3). And asking <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3) does not really help, since, on the one hand POSIX warns that the result of <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3) may be huge and unsuitable for mallocing memory, and on the other hand <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3) may return -1 to signify that <b>PATH_MAX</b> is not bounded. The <i>resolved_path == NULL</i> feature, not standardized in POSIX.1-2001, but standardized in POSIX.1-2008, allows this design problem to be avoided.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-realpath/">realpath</a></b>(1), <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2), <b><a href="/docs/linux/man/3-canonicalize_file_name/">canonicalize_file_name</a></b>(3), <b><a href="/docs/linux/man/3-getcwd/">getcwd</a></b>(3), <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3)</p>
