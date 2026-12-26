---

title: "is_selinux_mls_enabled(3)"
name: "is_selinux_mls_enabled"
section: "3"
letter: "i"
url: "/docs/linux/man/3-is_selinux_mls_enabled/"
description: "is_selinux_mls_enabled – check whether SELinux is enabled for (Multi Level Security) MLS"
---

<p>is_selinux_enabled – check whether SELinux is enabled</p> <h2>NAME</h2>
<p>is_selinux_mls_enabled - check whether SELinux is enabled for (Multi Level Security) MLS</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int is_selinux_enabled(void);
int is_selinux_mls_enabled(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>is_selinux_enabled</b>() returns 1 if SELinux is running or 0 if it is not.</p>
<p><b>is_selinux_mls_enabled</b>() returns 1 if SELinux is capable of running in MLS mode or 0 if it is not. To determine the policy in use on the system, use <b><a href="/docs/linux/man/3-selinux_getpolicytype/">selinux_getpolicytype</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
