---

title: "mkostemps(3)"
name: "mkostemps"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkostemps/"
description: "mkstemp, mkostemp, mkstemps, mkostemps – create a unique temporary file"
---

<p>mkstemp, mkostemp, mkstemps, mkostemps – create a unique temporary file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int mkstemp(char *template);
int mkostemp(char *template, int flags);
int mkstemps(char *template, int suffixlen);
int mkostemps(char *template, int suffixlen, int flags);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>mkstemp():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* glibc &gt;= 2.12: */ _POSIX_C_SOURCE &gt;= 200809L
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><p>mkostemp():</p><pre><code>    _GNU_SOURCE</code></pre><p>mkstemps():</p><pre><code>    /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><p>mkostemps():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mkstemp</b>() function generates a unique temporary filename from <i>template</i>, creates and opens the file, and returns an open file descriptor for the file.</p>
<p>The last six characters of <i>template</i> must be &quot;XXXXXX&quot; and these are replaced with a string that makes the filename unique. Since it will be modified, <i>template</i> must not be a string constant, but should be declared as a character array.</p>
<p>The file is created with permissions 0600, that is, read plus write for owner only. The returned file descriptor provides both read and write access to the file. The file is opened with the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) <b>O_EXCL</b> flag, guaranteeing that the caller is the process that creates the file.</p>
<p>The <b>mkostemp</b>() function is like <b>mkstemp</b>(), with the difference that the following bits—with the same meaning as for <b><a href="/docs/linux/man/2-open/">open</a></b>(2)—may be specified in <i>flags</i>: <b>O_APPEND</b>, <b>O_CLOEXEC</b>, and <b>O_SYNC</b>. Note that when creating the file, <b>mkostemp</b>() includes the values <b>O_RDWR</b>, <b>O_CREAT</b>, and <b>O_EXCL</b> in the <i>flags</i> argument given to <b><a href="/docs/linux/man/2-open/">open</a></b>(2); including these values in the <i>flags</i> argument given to <b>mkostemp</b>() is unnecessary, and produces errors on some systems.</p>
<p>The <b>mkstemps</b>() function is like <b>mkstemp</b>(), except that the string in <i>template</i> contains a suffix of <i>suffixlen</i> characters. Thus, <i>template</i> is of the form <i>prefixXXXXXXsuffix</i>, and the string XXXXXX is modified as for <b>mkstemp</b>().</p>
<p>The <b>mkostemps</b>() function is to <b>mkstemps</b>() as <b>mkostemp</b>() is to <b>mkstemp</b>().</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the file descriptor of the temporary file. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EEXIST</b></dt> 
<dd>Could not create a unique temporary filename. Now the contents of <i>template</i> are undefined.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>For <b>mkstemp</b>() and <b>mkostemp</b>(): The last six characters of <i>template</i> were not XXXXXX; now <i>template</i> is unchanged.</dd>
<dd>For <b>mkstemps</b>() and <b>mkostemps</b>(): <i>template</i> is less than <i>(6 + suffixlen)</i> characters long, or the last 6 characters before the suffix in <i>template</i> were not XXXXXX.</dd></dl>
<p>These functions may also fail with any of the errors described for <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mkstemp (), mkostemp (), mkstemps (), mkostemps ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>mkstemp</b>()</dt> 
<dd>POSIX.1-2001.</dd> 
<dt><b>mkstemps</b>()</dt> 
<dd>BSD.</dd> 
<dt><b>mkostemp</b>()</dt> 
 
<dt><b>mkostemps</b>()</dt> 
<dd>GNU.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>mkstemp</b>()</dt> 
<dd>4.3BSD, POSIX.1-2001.</dd> 
<dt><b>mkstemps</b>()</dt> 
<dd>glibc 2.11. BSD, Mac OS X, Solaris, Tru64.</dd> 
<dt><b>mkostemp</b>()</dt> 
<dd>glibc 2.7.</dd> 
<dt><b>mkostemps</b>()</dt> 
<dd>glibc 2.11.</dd>
</dl>
<p>In glibc versions 2.06 and earlier, the file is created with permissions 0666, that is, read and write for all users. This old behavior may be a security risk, especially since other UNIX flavors use 0600, and somebody might overlook this detail when porting programs. POSIX.1-2008 adds a requirement that the file be created with mode 0600.</p>
<p>More generally, the POSIX specification of <b>mkstemp</b>() does not say anything about file modes, so the application should make sure its file mode creation mask (see <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2)) is set appropriately before calling <b>mkstemp</b>() (and <b>mkostemp</b>()).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mkdtemp/">mkdtemp</a></b>(3), <b><a href="/docs/linux/man/3-mktemp/">mktemp</a></b>(3), <b><a href="/docs/linux/man/3-tempnam/">tempnam</a></b>(3), <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3), <b><a href="/docs/linux/man/3-tmpnam/">tmpnam</a></b>(3)</p>
