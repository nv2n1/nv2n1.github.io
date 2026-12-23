---
title: "ioctl_nsfs(2)"
name: "ioctl_nsfs"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_nsfs/"
description: "ioctl_nsfs – ioctl() operations for Linux namespaces"
---

<p>ioctl_nsfs – ioctl() operations for Linux namespaces</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/nsfs.h&gt;  /* Definition of NS_* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, unsigned long op, ...);</code></pre><h2>DESCRIPTION</h2> <h3>Discovering namespace relationships</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-ns_get_userns/">NS_GET_USERNS</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-ns_get_parent/">NS_GET_PARENT</a></b>(2const)</dt> 

</dl> <h3>Discovering the namespace type</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-ns_get_nstype/">NS_GET_NSTYPE</a></b>(2const)</dt> 

</dl> <h3>Discovering the owner of a user namespace</h3>
<dl> 
<dt><b><a href="/docs/linux/man/2-ns_get_owner_uid/">NS_GET_OWNER_UID</a></b>(2const)</dt> 

</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOTTY</b></dt> 
<dd><i>fd</i> does not refer to a <i>/proc/</i>pid<i>/ns/</i>* file.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7)</p>
