---
title: "_sysctl(2)"
name: "_sysctl"
section: "2"
letter: "_"
url: "/docs/linux/man/2-_sysctl/"
description: "sysctl – read/write system parameters"
---

<p>sysctl – read/write system parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
#include &lt;linux/sysctl.h&gt;
[[deprecated]] int _sysctl(struct __sysctl_args *args);</code></pre><h2>DESCRIPTION</h2>
<p><b>This system call no longer exists on current kernels!</b> See NOTES.</p>
<p>The <b>_sysctl</b>() call reads and/or writes kernel parameters. For example, the hostname, or the maximum number of open files. The argument has the form</p>

<pre>struct __sysctl_args {
    int    *name;    /* integer vector describing variable */
    int     nlen;    /* number of elements of this vector */
    void   *oldval;  /* 0 or address where to store old value */
    size_t *oldlenp; /* available room for old value,
                        overwritten by actual size of old value */
    void   *newval;  /* 0 or address of new value */
    size_t  newlen;  /* size of new value */
};
</pre><p>This call does a search in a tree structure, possibly resembling a directory tree under <i>/proc/sys</i>, and if the requested item is found calls some appropriate routine to read or modify the value.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>_sysctl</b>() returns 0. Otherwise, a value of -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
 
<dt><b>EPERM</b></dt> 
<dd>No search permission for one of the encountered &quot;directories&quot;, or no read permission where <i>oldval</i> was nonzero, or no write permission where <i>newval</i> was nonzero.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The invocation asked for the previous value by setting <i>oldval</i> non-NULL, but allowed zero room in <i>oldlenp</i>.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>name</i> was not found.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>4.4BSD, Linux 1.3.57. Removed in Linux 5.5, glibc 2.32.</p>
<p>Only Linux has the <i>/proc/sys</i> mirror, and the object naming schemes differ between Linux and 4.4BSD, but the declaration of the <b>sysctl</b>() function is the same in both.</p> <h2>NOTES</h2>
<p>Use of this system call was long discouraged: since Linux 2.6.24, uses of this system call result in warnings in the kernel log, and in Linux 5.5, the system call was finally removed. Use the <i>/proc/sys</i> interface instead.</p>
<p>Note that on older kernels where this system call still exists, it is available only if the kernel was configured with the <b>CONFIG_SYSCTL_SYSCALL</b> option. Furthermore, glibc does not provide a wrapper for this system call, necessitating the use of <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p> <h2>BUGS</h2>
<p>The object names vary between kernel versions, making this system call worthless for applications.</p>
<p>Not all available objects are properly documented.</p>
<p>It is not yet possible to change operating system by writing to <i>/proc/sys/kernel/ostype</i>.</p> <h2>EXAMPLES</h2>
<pre>#define _GNU_SOURCE
#include &lt;stdcountof.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/syscall.h&gt;
#include &lt;unistd.h&gt;
#include &lt;linux/sysctl.h&gt;
int _sysctl(struct __sysctl_args *args);
#define OSNAMESZ 100
int
main(void)
{
    int                   name[] = { CTL_KERN, KERN_OSTYPE };
    char                  osname[OSNAMESZ];
    size_t                osnamelth;
    struct __sysctl_args  args;
    memset(&amp;args, 0, sizeof(args));
    args.name = name;
    args.nlen = countof(name);
    args.oldval = osname;
    args.oldlenp = &amp;osnamelth;
    osnamelth = sizeof(osname);
    if (syscall(SYS__sysctl, &amp;args) == -1) {
        perror(&quot;_sysctl&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;This machine is running %*s\n&quot;, (int) osnamelth, osname);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
