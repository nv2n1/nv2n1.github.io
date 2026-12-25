---
title: "NS_GET_NSTYPE(2)"
name: "ns_get_nstype"
section: "2"
letter: "n"
url: "/docs/linux/man/2-ns_get_nstype/"
description: "ns_get_nstype – discovering the namespace type"
---

<p>NS_GET_NSTYPE – discovering the namespace type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/nsfs.h&gt;  /* Definition of NS_GET_NSTYPE */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, NS_GET_NSTYPE);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>NS_GET_NSTYPE</b> operation can be used to discover the type of namespace referred to by the file descriptor <i>fd</i>.</p>
<p><i>fd</i> refers to a <i>/proc/</i>pid<i>/ns/*</i> file.</p> <h2>RETURN VALUE</h2>
<p>On success, the return value is one of the <b>CLONE_NEW*</b> values that can be specified to <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) or <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2) in order to create a namespace.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.11.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_nsfs/">ioctl_nsfs</a></b>(2)</p>
