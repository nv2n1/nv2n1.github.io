---
title: "audit_close(3)"
name: "audit_close"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_close/"
description: "audit_close – Close the audit netlink socket connection"
---

<p>audit_close – Close the audit netlink socket connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
void audit_close(int fd);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_close</b>() closes the NETLINK_AUDIT socket that communicates with the kernel part of the Linux Audit Subsystem. <i>fd</i> must have been returned by <b><a href="/docs/linux/man/3-audit_open/">audit_open</a></b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_open/">audit_open</a></b>(3), <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
