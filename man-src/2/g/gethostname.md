---

title: "gethostname(2)"
name: "gethostname"
section: "2"
letter: "g"
url: "/docs/linux/man/2-gethostname/"
description: "gethostname, sethostname – get/set hostname"
---

<p>gethostname, sethostname – get/set hostname</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int gethostname(char *name, size_t size);
int sethostname(const char *name, size_t size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>gethostname():</p><pre><code>    _XOPEN_SOURCE &gt;= 500 || _POSIX_C_SOURCE &gt;= 200112L
        || /* glibc 2.19 and earlier */ _BSD_SOURCE</code></pre><p>sethostname():</p><pre><code>    Since glibc 2.21:
        _DEFAULT_SOURCE
    In glibc 2.19 and 2.20:
        _DEFAULT_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)
    Up to and including glibc 2.19:
        _BSD_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)</code></pre><h2>DESCRIPTION</h2>
<p>These system calls are used to access or to change the system hostname. More precisely, they operate on the hostname associated with the calling process's UTS namespace.</p>
<p><b>sethostname</b>() sets the hostname to the value given in the character array <i>name</i>. The <i>size</i> argument specifies the number of bytes in <i>name</i>. (Thus, <i>name</i> does not require a terminating null byte.)</p>
<p><b>gethostname</b>() returns the null-terminated hostname in the character array <i>name</i>, which has a size of <i>size</i> bytes. If the null-terminated hostname is too large to fit, then the name is truncated, and no error is returned (but see VERSIONS below). POSIX.1 says that if such truncation occurs, then it is unspecified whether the returned buffer includes a terminating null byte.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>name</i> is an invalid address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>size</i> is negative or, for <b>sethostname</b>(), <i>size</i> is larger than the maximum allowed size.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>(glibc <b>gethostname</b>()) <i>size</i> is smaller than the actual size. (Before glibc 2.1, glibc uses <b>EINVAL</b> for this case.)</dd> 
<dt><b>EPERM</b></dt> 
<dd>For <b>sethostname</b>(), the caller did not have the <b>CAP_SYS_ADMIN</b> capability in the user namespace associated with its UTS namespace (see <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7)).</dd>
</dl> <h2>VERSIONS</h2>
<p>SUSv2 guarantees that &quot;Host names are limited to 255 bytes&quot;. POSIX.1 guarantees that &quot;Host names (not including the terminating null byte) are limited to <b>HOST_NAME_MAX</b> bytes&quot;. On Linux, <b>HOST_NAME_MAX</b> is defined with the value 64, which has been the limit since Linux 1.0 (earlier kernels imposed a limit of 8 bytes).</p> <h3>C library/kernel differences</h3>
<p>The GNU C library does not employ the <b>gethostname</b>() system call; instead, it implements <b>gethostname</b>() as a library function that calls <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2) and copies up to <i>size</i> bytes from the returned <i>nodename</i> field into <i>name</i>. Having performed the copy, the function then checks if the length of the <i>nodename</i> was greater than or equal to <i>size</i>, and if it is, then the function returns -1 with <i>errno</i> set to <b>ENAMETOOLONG</b>; in this case, a terminating null byte is not included in the returned <i>name</i>.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>gethostname</b>()</dt> 
<dd>POSIX.1-2024.</dd> 
<dt><b>sethostname</b>()</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>gethostname</b>()</dt> 
<dd>4.2BSD, SVr4, POSIX.1-2001.</dd> 
<dt><b>sethostname</b>()</dt> 
<dd>4.2BSD, SVr4.</dd>
</dl>
<p>Versions of glibc before glibc 2.2 handle the case where the length of the <i>nodename</i> was greater than or equal to <i>size</i> differently: nothing is copied into <i>name</i> and the function returns -1 with <i>errno</i> set to <b>ENAMETOOLONG</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-hostname/">hostname</a></b>(1), <b><a href="/docs/linux/man/2-getdomainname/">getdomainname</a></b>(2), <b><a href="/docs/linux/man/2-setdomainname/">setdomainname</a></b>(2), <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2), <b><a href="/docs/linux/man/7-uts_namespaces/">uts_namespaces</a></b>(7)</p>
