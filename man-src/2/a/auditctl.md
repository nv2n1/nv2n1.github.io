---
title: "auditctl(2)"
name: "auditctl"
section: "2"
letter: "a"
url: "/docs/linux/man/2-auditctl/"
description: "auditctl – configure system audit parameters"
---

<p><code>auditctl</code> – configure system audit parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bsm/audit.h&gt;
int
auditctl(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>auditctl</code>() system call directs the kernel to open a new audit trail log file. It requires an appropriate privilege. The <code>auditctl</code>() system call opens new files, but auditon(2) is used to disable the audit log.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>auditctl</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The path is invalid.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The process does not have sufficient permission to complete the operation.</dd>
</dl> <h2>SEE ALSO</h2>
<p>auditon(2), libbsm(3), <a href="/docs/linux/man/8-auditd/">auditd</a>(8)</p> <h2>HISTORY</h2>
<p>The OpenBSM implementation was created by McAfee Research, the security division of McAfee Inc., under contract to Apple Computer Inc. in 2004. It was subsequently adopted by the TrustedBSD Project as the foundation for the OpenBSM distribution.</p> <h2>AUTHORS</h2>
<p>This software was created by McAfee Research, the security research division of McAfee, Inc., under contract to Apple Computer Inc. Additional authors include Wayne Salamon, Robert Watson, and SPARTA Inc.</p>
<p>The Basic Security Module (BSM) interface to audit records and audit event stream format were defined by Sun Microsystems.</p>
<p>This manual page was written by Robert Watson ⟨rwatson@FreeBSD.org⟩.</p>
