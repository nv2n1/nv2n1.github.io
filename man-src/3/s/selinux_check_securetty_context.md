---
title: "selinux_check_securetty_context(3)"
name: "selinux_check_securetty_context"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_check_securetty_context/"
description: "selinux_check_securetty_context – check whether a SELinux tty security context is defined as a securetty context"
---

<p>selinux_check_securetty_context – check whether a SELinux tty security context is defined as a securetty context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int selinux_check_securetty_context(const char
    *tty_context);</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_check_securetty_context</b>() returns 0 if tty_context is a securetty context, returns &lt; 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
