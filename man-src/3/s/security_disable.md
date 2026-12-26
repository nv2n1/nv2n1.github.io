---
title: "security_disable(3)"
name: "security_disable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-security_disable/"
description: "security_disable – disable the SELinux kernel code at runtime"
---

<p>security_disable – disable the SELinux kernel code at runtime</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int security_disable(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>security_disable</b>() disables the SELinux kernel code, unregisters selinuxfs from <i>/proc/filesystems</i>, and then unmounts <i>/sys/fs/selinux</i>.</p>
<p>This function is only supported on Linux 6.3 and earlier, and can only be called at runtime and prior to the initial policy load. After the initial policy load, the SELinux kernel code cannot be disabled, but only placed in &quot;permissive&quot; mode by using <b><a href="/docs/linux/man/3-security_setenforce/">security_setenforce</a>(3).</b></p> <h2>RETURN VALUE</h2>
<p><b>security_disable</b>() returns zero on success or -1 on error.</p> <h2>AUTHOR</h2>
<p>This manual page has been written by Guido Trentalancia &lt;guido@trentalancia.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8),<b> setenforce </b>(8)</p>
