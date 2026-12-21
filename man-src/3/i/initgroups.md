---

title: "initgroups(3)"
name: "initgroups"
section: "3"
letter: "i"
url: "/docs/linux/man/3-initgroups/"
description: "initgroups – initialize the supplementary group access list"
---

<p>initgroups – initialize the supplementary group access list</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;grp.h&gt;
int initgroups(const char *user, gid_t group);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>initgroups():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>initgroups</b>() function initializes the group access list by reading the group database <i>/etc/group</i> and using all groups of which <i>user</i> is a member. The additional group <i>group</i> is also added to the list.</p>
<p>The <i>user</i> argument must be non-NULL.</p> <h2>RETURN VALUE</h2>
<p>The <b>initgroups</b>() function returns 0 on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to allocate group information structure.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process has insufficient privilege. See the underlying system call <b><a href="/docs/linux/man/2-setgroups/">setgroups</a></b>(2).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/group</i></dt> 
<dd>group database file</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>initgroups ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getgroups/">getgroups</a></b>(2), <b><a href="/docs/linux/man/2-setgroups/">setgroups</a></b>(2), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)</p>
