---
title: "selinux_getpolicytype(3)"
name: "selinux_getpolicytype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_getpolicytype/"
description: "selinux_getpolicytype – get the type of SELinux policy running on the system"
---

<p>selinux_getpolicytype – get the type of SELinux policy running on the system</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int selinux_getpolicytype(char
  **policytype);</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_getpolicytype</b>() Reads the contents of the <i>/etc/selinux/config</i> file to determine the SELinux policy used on the system, and sets <i>policytype</i> accordingly. Free <i>policytype</i> with <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On failure, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
