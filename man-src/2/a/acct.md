---

title: "acct(2)"
name: "acct"
section: "2"
letter: "a"
url: "/docs/linux/man/2-acct/"
description: "acct – switch process accounting on or off"
---

<p>acct – switch process accounting on or off</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int acct(const char *_Nullable path);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>acct():</p><pre><code>    Since glibc 2.21:
        _DEFAULT_SOURCE
    In glibc 2.19 and 2.20:
        _DEFAULT_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)
    Up to and including glibc 2.19:
        _BSD_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>acct</b>() system call enables or disables process accounting. If called with the pathname of an existing file as its argument, accounting is turned on, and records for each terminating process are appended to the file as it terminates. An argument of NULL causes accounting to be turned off.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Write permission is denied for the specified file, or search permission is denied for one of the directories in the path prefix of <i>path</i> (see also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7)), or <i>path</i> is not a regular file.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> points outside your accessible address space.</dd> 
<dt><b>EIO</b></dt> 
<dd>Error writing to the file <i>path</i>.</dd> 
<dt><b>EISDIR</b></dt> 
<dd><i>path</i> is a directory.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in resolving <i>path</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> was too long.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The specified <i>path</i> does not exist.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>BSD process accounting has not been enabled when the operating system kernel was compiled. The kernel configuration parameter controlling this feature is <b>CONFIG_BSD_PROCESS_ACCT</b>.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component used as a directory in <i>path</i> is not in fact a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process has insufficient privilege to enable process accounting. On Linux, the <b>CAP_SYS_PACCT</b> capability is required.</dd> 
<dt><b>EROFS</b></dt> 
<dd><i>path</i> refers to a file on a read-only filesystem.</dd> 
<dt><b>EUSERS</b></dt> 
<dd>There are no more free file structures or we ran out of memory.</dd>
</dl> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr4, 4.3BSD.</p> <h2>NOTES</h2>
<p>No accounting is produced for programs running when a system crash occurs. In particular, nonterminating processes are never accounted for.</p>
<p>The structure of the records written to the accounting file is described in <b><a href="/docs/linux/man/5-acct/">acct</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-acct/">acct</a></b>(5)</p>
