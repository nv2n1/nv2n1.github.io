---

title: "setdomainname(2)"
name: "setdomainname"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setdomainname/"
description: "getdomainname, setdomainname – get/set NIS domain name"
---

<p>getdomainname, setdomainname – get/set NIS domain name</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int getdomainname(size_t size;
                  char name[size], size_t size);
int setdomainname(size_t size;
                  const char name[size], size_t size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getdomainname(), setdomainname():</p><pre><code>    Since glibc 2.21:
        _DEFAULT_SOURCE
    In glibc 2.19 and 2.20:
        _DEFAULT_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)
    Up to and including glibc 2.19:
        _BSD_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)</code></pre><h2>DESCRIPTION</h2>
<p>These functions are used to access or to change the NIS domain name of the host system. More precisely, they operate on the NIS domain name associated with the calling process's UTS namespace.</p>
<p><b>setdomainname</b>() sets the domain name to the value given in the character array <i>name</i>. The <i>size</i> argument specifies the number of bytes in <i>name</i>. (Thus, <i>name</i> does not require a terminating null byte.)</p>
<p><b>getdomainname</b>() returns the null-terminated domain name in the character array <i>name</i>, which has a size of <i>size</i> bytes. If the null-terminated domain name requires more than <i>len</i> bytes, <b>getdomainname</b>() returns the first <i>len</i> bytes (glibc) or gives an error (libc).</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>setdomainname</b>() can fail with the following errors:</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>name</i> pointed outside of user address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>size</i> was negative or too large.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller did not have the <b>CAP_SYS_ADMIN</b> capability in the user namespace associated with its UTS namespace (see <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7)).</dd>
</dl>
<p><b>getdomainname</b>() can fail with the following errors:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>For <b>getdomainname</b>() under libc: <i>name</i> is NULL or <i>name</i> is equal or longer than <i>size</i> bytes.</dd>
</dl> <h2>VERSIONS</h2>
<p>On most Linux architectures (including x86), there is no <b>getdomainname</b>() system call; instead, glibc implements <b>getdomainname</b>() as a library function that returns a copy of the <i>domainname</i> field returned from a call to <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2).</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Since Linux 1.0, the limit on the size of a domain name, including the terminating null byte, is 64 bytes. In older kernels, it was 8 bytes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2), <b><a href="/docs/linux/man/2-sethostname/">sethostname</a></b>(2), <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2), <b><a href="/docs/linux/man/7-uts_namespaces/">uts_namespaces</a></b>(7)</p>
