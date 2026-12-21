---

title: "oldolduname(2)"
name: "oldolduname"
section: "2"
letter: "o"
url: "/docs/linux/man/2-oldolduname/"
description: "uname – get name and information about current kernel"
---

<p>uname – get name and information about current kernel</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/utsname.h&gt;
int uname(struct utsname *buf);</code></pre><h2>DESCRIPTION</h2>
<p><b>uname</b>() returns system information in the structure pointed to by <i>buf</i>. The <i>utsname</i> struct is defined in <i>&lt;sys/utsname.h&gt;</i>:</p>

<pre>struct utsname {
    char sysname[];    /* Operating system name (e.g., &quot;Linux&quot;) */
    char nodename[];   /* Name within communications network
                          to which the node is attached, if any */
    char release[];    /* Operating system release
                          (e.g., &quot;2.6.28&quot;) */
    char version[];    /* Operating system version */
    char machine[];    /* Hardware type identifier */
#ifdef _GNU_SOURCE
    char domainname[]; /* NIS or YP domain name */
#endif
};
</pre><p>The length of the arrays in a <i>struct utsname</i> is unspecified (see VERSIONS and HISTORY); the fields are terminated by a null byte ('\0').</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>buf</i> is not valid.</dd>
</dl> <h2>VERSIONS</h2>
<p>The <i>domainname</i> member (the NIS or YP domain name) is a GNU extension.</p>
<p>The length of the fields in the struct varies. Some operating systems or libraries use a hardcoded 9 or 33 or 65 or 257. Other systems use <b>SYS_NMLN</b> or <b>_SYS_NMLN</b> or <b>UTSLEN</b> or <b>_UTSNAME_LENGTH</b>. Clearly, it is a bad idea to use any of these constants; just use sizeof(...). SVr4 uses 257, &quot;to support Internet hostnames&quot; —this is the largest value likely to be encountered in the wild—.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.4BSD.</p> <h3>C library/kernel differences</h3>
<p>Over time, increases in the size of the <i>utsname</i> structure have led to three successive versions of <b>uname</b>(): <i>sys_olduname</i>() (slot <i>__NR_oldolduname</i>), <i>sys_uname</i>() (slot <i>__NR_olduname</i>), and <i>sys_newuname</i>() (slot <i>__NR_uname)</i>. The first one used length 9 for all fields; the second used 65; the third also uses 65 but adds the <i>domainname</i> field. The glibc <b>uname</b>() wrapper function hides these details from applications, invoking the most recent version of the system call provided by the kernel.</p> <h2>NOTES</h2>
<p>The kernel has the name, release, version, and supported machine type built in. Conversely, the <i>nodename</i> field is configured by the administrator to match the network (this is what the BSD historically calls the &quot;hostname&quot;, and is set via <b><a href="/docs/linux/man/2-sethostname/">sethostname</a></b>(2)). Similarly, the <i>domainname</i> field is set via <b><a href="/docs/linux/man/2-setdomainname/">setdomainname</a></b>(2).</p>
<p>Part of the utsname information is also accessible via <i>/proc/sys/kernel/</i>{<i>ostype</i>, <i>hostname</i>, <i>osrelease</i>, <i>version</i>, <i>domainname</i>}.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-uname/">uname</a></b>(1), <b><a href="/docs/linux/man/2-getdomainname/">getdomainname</a></b>(2), <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2), <b><a href="/docs/linux/man/7-uts_namespaces/">uts_namespaces</a></b>(7)</p>
