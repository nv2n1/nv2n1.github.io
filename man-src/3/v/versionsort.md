---
title: "versionsort(3)"
name: "versionsort"
section: "3"
letter: "v"
url: "/docs/linux/man/3-versionsort/"
description: "scandir, scandirat, alphasort, versionsort – scan a directory for matching entries"
---

<p>scandir, scandirat, alphasort, versionsort – scan a directory for matching entries</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dirent.h&gt;
int scandir(const char *restrict dirp,
            struct dirent ***restrict namelist,
            typeof(int (const struct dirent *)) *filter,
            typeof(int (const struct dirent **, const struct dirent **))
                *compar);
int alphasort(const struct dirent **a, const struct dirent **b);
int versionsort(const struct dirent **a, const struct dirent **b);
#include &lt;fcntl.h&gt;          /* Definition of AT_* constants */
#include &lt;dirent.h&gt;
int scandirat(int dirfd, const char *restrict dirp,
            struct dirent ***restrict namelist,
            typeof(int (const struct dirent *)) *filter,
            typeof(int (const struct dirent **, const struct dirent **))
                *compar);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>scandir(), alphasort():</p><pre><code>    /* Since glibc 2.10: */ _POSIX_C_SOURCE &gt;= 200809L
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>versionsort():</p><pre><code>    _GNU_SOURCE</code></pre><p>scandirat():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>scandir</b>() function scans the directory <i>dirp</i>, calling <i>filter</i>() on each directory entry. Entries for which <i>filter</i>() returns nonzero are stored in strings allocated via <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), sorted using <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3) with the comparison function <i>compar</i>(), and collected in array <i>namelist</i> which is allocated via <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3). If <i>filter</i> is NULL, all entries are selected.</p>
<p>The <b>alphasort</b>() and <b>versionsort</b>() functions can be used as the comparison function <i>compar</i>(). The former sorts directory entries using <b><a href="/docs/linux/man/3-strcoll/">strcoll</a></b>(3), the latter using <b><a href="/docs/linux/man/3-strverscmp/">strverscmp</a></b>(3) on the strings <i>(*a)-&gt;d_name</i> and <i>(*b)-&gt;d_name</i>.</p> <h3>scandirat()</h3>
<p>The <b>scandirat</b>() function operates in exactly the same way as <b>scandir</b>(), except for the differences described here.</p>
<p>If <i>dirp</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b>scandir</b>() for a relative pathname).</p>
<p>If <i>dirp</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>dirp</i> is interpreted relative to the current working directory of the calling process (like <b>scandir</b>()).</p>
<p>If <i>dirp</i> is absolute, then <i>dirfd</i> is ignored.</p>
<p>See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of the need for <b>scandirat</b>().</p> <h2>RETURN VALUE</h2>
<p>The <b>scandir</b>() function returns the number of directory entries selected. On error, -1 is returned, with <i>errno</i> set to indicate the error.</p>
<p>The <b>alphasort</b>() and <b>versionsort</b>() functions return an integer less than, equal to, or greater than zero if the first argument is considered to be respectively less than, equal to, or greater than the second.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>(<b>scandirat</b>()) <i>dirp</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The path in <i>dirp</i> does not exist.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to complete the operation.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>The path in <i>dirp</i> is not a directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>(<b>scandirat</b>()) <i>dirp</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>scandir (), scandirat ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>alphasort (), versionsort ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>alphasort</b>()</dt> 
 
<dt><b>scandir</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>versionsort</b>()</dt> 
 
<dt><b>scandirat</b>()</dt> 
<dd>GNU.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>alphasort</b>()</dt> 
 
<dt><b>scandir</b>()</dt> 
<dd>4.3BSD, POSIX.1-2008.</dd> 
<dt><b>versionsort</b>()</dt> 
<dd>glibc 2.1.</dd> 
<dt><b>scandirat</b>()</dt> 
<dd>glibc 2.15.</dd>
</dl> <h2>NOTES</h2>
<p>Since glibc 2.1, <b>alphasort</b>() calls <b><a href="/docs/linux/man/3-strcoll/">strcoll</a></b>(3); earlier it used <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3).</p>
<p>Before glibc 2.10, the two arguments of <b>alphasort</b>() and <b>versionsort</b>() were typed as <i>const void *</i>. When <b>alphasort</b>() was standardized in POSIX.1-2008, the argument type was specified as the type-safe <i>const struct dirent **</i>, and glibc 2.10 changed the definition of <b>alphasort</b>() (and the nonstandard <b>versionsort</b>()) to match the standard.</p> <h2>EXAMPLES</h2>
<p>The program below prints a list of the files in the current directory in reverse order.</p> <h3>Program source</h3>

<pre>#define _DEFAULT_SOURCE
#include &lt;dirent.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(void)
{
    struct dirent **namelist;
    int n;
    n = scandir(&quot;.&quot;, &amp;namelist, NULL, alphasort);
    if (n == -1) {
        perror(&quot;scandir&quot;);
        exit(EXIT_FAILURE);
    }
    while (n--) {
        printf(&quot;%s\n&quot;, namelist[n]-&gt;d_name);
        free(namelist[n]);
    }
    free(namelist);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-closedir/">closedir</a></b>(3), <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3), <b>opendir</b>(3), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3), <b><a href="/docs/linux/man/3-rewinddir/">rewinddir</a></b>(3), <b><a href="/docs/linux/man/3-seekdir/">seekdir</a></b>(3), <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3), <b><a href="/docs/linux/man/3-strcoll/">strcoll</a></b>(3), <b><a href="/docs/linux/man/3-strverscmp/">strverscmp</a></b>(3), <b><a href="/docs/linux/man/3-telldir/">telldir</a></b>(3)</p>
