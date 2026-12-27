---
title: "audit_can_read(3)"
name: "audit_can_read"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_can_read/"
description: "audit_can_control, audit_can_write, audit_can_read – test audit related capabilities"
---

<p>audit_can_control, audit_can_write, audit_can_read – test audit related capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_can_control(void);
int audit_can_write(void);
int audit_can_read(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_can_control</b>() returns 1 if the calling process possesses the <b>CAP_AUDIT_CONTROL</b> capability, otherwise 0. <b>audit_can_write</b>() returns 1 if <b>CAP_AUDIT_WRITE</b> is available. <b>audit_can_read</b>() returns 1 if <b>CAP_AUDIT_READ</b> is present. When libcap-ng support is not available these functions return 1 only when the effective UID is 0.</p> <h2>RETURN VALUE</h2>
<p>These functions return 1 when the capability is present and 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_open/">audit_open</a></b>(3).</p> <h2>AUTHOR</h2>
<p>Steve Grubb</p>
