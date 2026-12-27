---
title: "audit_syscall_to_name(3)"
name: "audit_syscall_to_name"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_syscall_to_name/"
description: "audit_syscall_to_name – Convert the numeric syscall value to the syscall name"
---

<p>audit_syscall_to_name – Convert the numeric syscall value to the syscall name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
const char *audit_syscall_to_name(int sc, int machine);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_syscall_to_name</b>() converts the numeric syscall value to the syscall name. <i>sc</i> is the numeric syscall value. <i>machine</i> is the enum value of the machine type defined in machine_t. <i>machine</i> can be obtained by calling <b><a href="/docs/linux/man/3-audit_detect_machine/">audit_detect_machine</a></b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Returns NULL if an error occurs; otherwise, the return value is the syscall name.</p>
 <h2>SEE ALSO</h2>
<p><b>audit_name_to_syscall</b>(3), <b><a href="/docs/linux/man/3-audit_detect_machine/">audit_detect_machine</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
