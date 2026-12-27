---
title: "audit_name_to_syscall(3)"
name: "audit_name_to_syscall"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_name_to_syscall/"
description: "audit_name_to_syscall – Convert the syscall name to the numeric syscall value"
---

<p>audit_name_to_syscall – Convert the syscall name to the numeric syscall value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_name_to_syscall(const char *sc, int machine);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_name_to_syscall</b>() converts the syscall name to the numeric syscall value. <i>sc</i> is the syscall name. <i>machine</i> is the enum value of the machine type defined in machine_t. <i>machine</i> can be obtained by calling <b><a href="/docs/linux/man/3-audit_detect_machine/">audit_detect_machine</a></b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Returns -1 if an error occurs; otherwise, the return value is the numeric syscall value.</p>
 <h2>SEE ALSO</h2>
<p><b>audit_syscall_to_name</b>(3), <b><a href="/docs/linux/man/3-audit_detect_machine/">audit_detect_machine</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
