---

title: "fpathconf(3)"
name: "fpathconf"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fpathconf/"
description: "fpathconf, pathconf – get configuration values for files"
---

<p>fpathconf, pathconf – get configuration values for files</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
long fpathconf(int fd, int name);
long pathconf(const char *path, int name);</code></pre><h2>DESCRIPTION</h2>
<p><b>fpathconf</b>() gets a value for the configuration option <i>name</i> for the open file descriptor <i>fd</i>.</p>
<p><b>pathconf</b>() gets a value for configuration option <i>name</i> for the filename <i>path</i>.</p>
<p>The corresponding macros defined in <i>&lt;unistd.h&gt;</i> are minimum values; if an application wants to take advantage of values which may change, a call to <b>fpathconf</b>() or <b>pathconf</b>() can be made, which may yield more liberal results.</p>
<p>Setting <i>name</i> equal to one of the following constants returns the following configuration options:</p>
<dl> 
<dt><b>_PC_LINK_MAX</b></dt> 
<dd>The maximum number of links to the file. If <i>fd</i> or <i>path</i> refer to a directory, then the value applies to the whole directory. The corresponding macro is <b>_POSIX_LINK_MAX</b>.</dd> 
<dt><b>_PC_MAX_CANON</b></dt> 
<dd>The maximum length of a formatted input line, where <i>fd</i> or <i>path</i> must refer to a terminal. The corresponding macro is <b>_POSIX_MAX_CANON</b>.</dd> 
<dt><b>_PC_MAX_INPUT</b></dt> 
<dd>The maximum length of an input line, where <i>fd</i> or <i>path</i> must refer to a terminal. The corresponding macro is <b>_POSIX_MAX_INPUT</b>.</dd> 
<dt><b>_PC_NAME_MAX</b></dt> 
<dd>The maximum length of a filename in the directory <i>path</i> or <i>fd</i> that the process is allowed to create. The corresponding macro is <b>_POSIX_NAME_MAX</b>.</dd> 
<dt><b>_PC_PATH_MAX</b></dt> 
<dd>The maximum length of a relative pathname when <i>path</i> or <i>fd</i> is the current working directory. The corresponding macro is <b>_POSIX_PATH_MAX</b>.</dd> 
<dt><b>_PC_PIPE_BUF</b></dt> 
<dd>The maximum number of bytes that can be written atomically to a pipe of FIFO. For <b>fpathconf</b>(), <i>fd</i> should refer to a pipe or FIFO. For <b>fpathconf</b>(), <i>path</i> should refer to a FIFO or a directory; in the latter case, the returned value corresponds to FIFOs created in that directory. The corresponding macro is <b>_POSIX_PIPE_BUF</b>.</dd> 
<dt><b>_PC_CHOWN_RESTRICTED</b></dt> 
<dd>This returns a positive value if the use of <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2) and <b><a href="/docs/linux/man/2-fchown/">fchown</a></b>(2) for changing a file's user ID is restricted to a process with appropriate privileges, and changing a file's group ID to a value other than the process's effective group ID or one of its supplementary group IDs is restricted to a process with appropriate privileges. According to POSIX.1, this variable shall always be defined with a value other than -1. The corresponding macro is <b>_POSIX_CHOWN_RESTRICTED</b>.</dd>
<dd>If <i>fd</i> or <i>path</i> refers to a directory, then the return value applies to all files in that directory.</dd></dl>
<dl> 
<dt><b>_PC_NO_TRUNC</b></dt> 
<dd>This returns nonzero if accessing filenames longer than <b>_POSIX_NAME_MAX</b> generates an error. The corresponding macro is <b>_POSIX_NO_TRUNC</b>.</dd> 
<dt><b>_PC_VDISABLE</b></dt> 
<dd>This returns nonzero if special character processing can be disabled, where <i>fd</i> or <i>path</i> must refer to a terminal.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The return value of these functions is one of the following:</p>
<dl> 
<dt>•</dt> 
<dd>On error, -1 is returned and <i>errno</i> is set to indicate the error (for example, <b>EINVAL</b>, indicating that <i>name</i> is invalid).</dd> 
<dt>•</dt> 
<dd>If <i>name</i> corresponds to a maximum or minimum limit, and that limit is indeterminate, -1 is returned and <i>errno</i> is not changed. (To distinguish an indeterminate limit from an error, set <i>errno</i> to zero before the call, and then check whether <i>errno</i> is nonzero when -1 is returned.)</dd> 
<dt>•</dt> 
<dd>If <i>name</i> corresponds to an option, a positive value is returned if the option is supported, and -1 is returned if the option is not supported.</dd> 
<dt>•</dt> 
<dd>Otherwise, the current value of the option or limit is returned. This value will not be more restrictive than the corresponding value that was described to the application in <i>&lt;unistd.h&gt;</i> or <i>&lt;limits.h&gt;</i> when the application was compiled.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>(<b>pathconf</b>()) Search permission is denied for one of the directories in the path prefix of <i>path</i>.</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>fpathconf</b>()) <i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>name</i> is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The implementation does not support an association of <i>name</i> with the specified file.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>(<b>pathconf</b>()) Too many symbolic links were encountered while resolving <i>path</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>(<b>pathconf</b>()) <i>path</i> is too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>(<b>pathconf</b>()) A component of <i>path</i> does not exist, or <i>path</i> is an empty string.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>(<b>pathconf</b>()) A component used as a directory in <i>path</i> is not in fact a directory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fpathconf (), pathconf ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>Files with name lengths longer than the value returned for <i>name</i> equal to <b>_PC_NAME_MAX</b> may exist in the given directory.</p>
<p>Some returned values may be huge; they are not suitable for allocating memory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getconf/">getconf</a></b>(1), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2), <b>confstr</b>(3), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3)</p>
