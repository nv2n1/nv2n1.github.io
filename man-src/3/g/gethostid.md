---

title: "gethostid(3)"
name: "gethostid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gethostid/"
description: "gethostid, sethostid – get or set the unique identifier of the current host"
---

<p>gethostid, sethostid – get or set the unique identifier of the current host</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
long gethostid(void);
int sethostid(long hostid);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>gethostid():</p><pre><code>    Since glibc 2.20:
        _DEFAULT_SOURCE || _XOPEN_SOURCE &gt;= 500
    Up to and including glibc 2.19:
        _BSD_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><p>sethostid():</p><pre><code>    Since glibc 2.21:
        _DEFAULT_SOURCE
    In glibc 2.19 and 2.20:
        _DEFAULT_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)
    Up to and including glibc 2.19:
        _BSD_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)</code></pre><h2>DESCRIPTION</h2>
<p><b>gethostid</b>() and <b>sethostid</b>() respectively get or set a unique 32-bit identifier for the current machine. The 32-bit identifier was intended to be unique among all UNIX systems in existence. This normally resembles the Internet address for the local machine, as returned by <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3), and thus usually never needs to be set.</p>
<p>The <b>sethostid</b>() call is restricted to the superuser.</p> <h2>RETURN VALUE</h2>
<p><b>gethostid</b>() returns the 32-bit identifier for the current host as set by <b>sethostid</b>().</p>
<p>On success, <b>sethostid</b>() returns 0; on error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>sethostid</b>() can fail with the following errors:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The caller did not have permission to write to the file used to store the host ID.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process's effective user or group ID is not the same as its corresponding real ID.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gethostid ()</td> <td>Thread safety</td> <td>MT-Safe hostid env locale</td> </tr> <tr> <td>sethostid ()</td> <td>Thread safety</td> <td>MT-Unsafe const:hostid</td> </tr>
</table> <h2>VERSIONS</h2>
<p>In the glibc implementation, the <i>hostid</i> is stored in the file <i>/etc/hostid</i>. (Before glibc 2.2, the file <i>/var/adm/hostid</i> was used.)</p>
<p>In the glibc implementation, if <b>gethostid</b>() cannot open the file containing the host ID, then it obtains the hostname using <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2), passes that hostname to <b><a href="/docs/linux/man/3-gethostbyname_r/">gethostbyname_r</a></b>(3) in order to obtain the host's IPv4 address, and returns a value obtained by bit-twiddling the IPv4 address. (This value may not be unique.)</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>gethostid</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>sethostid</b>()</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<p>4.2BSD; dropped in 4.4BSD. SVr4 and POSIX.1-2001 include <b>gethostid</b>() but not <b>sethostid</b>().</p> <h2>BUGS</h2>
<p>It is impossible to ensure that the identifier is globally unique.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-hostid/">hostid</a></b>(1), <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3)</p>
