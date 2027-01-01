---
title: "audit(2)"
name: "audit"
section: "2"
letter: "a"
url: "/docs/linux/man/2-audit/"
description: "audit – commit BSM audit record to audit log"
---

<p><code>audit</code> – commit BSM audit record to audit log</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bsm/audit.h&gt;
int
audit(const char *record, u_int length);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>audit</code>() system call submits a completed BSM audit record to the system audit log.</p>
<p>The <var>record</var> argument is a pointer to the specific event to be recorded and <var>length</var> is the size in bytes of the data to be written.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>audit</code>() system call will fail and the data never written if:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>record</var> argument is beyond the allocated address space of the process.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The token ID is invalid or <var>length</var> is larger than <code>MAXAUDITDATA</code>.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The process does not have sufficient permission to complete the operation.</dd>
</dl> <h2>SEE ALSO</h2>
<p>auditon(2), getaudit(2), getaudit_addr(2), getauid(2), setaudit(2), setaudit_addr(2), setauid(2), libbsm(3)</p> <h2>HISTORY</h2>
<p>The OpenBSM implementation was created by McAfee Research, the security division of McAfee Inc., under contract to Apple Computer Inc. in 2004. It was subsequently adopted by the TrustedBSD Project as the foundation for the OpenBSM distribution.</p> <h2>AUTHORS</h2>
<p>This software was created by McAfee Research, the security research division of McAfee, Inc., under contract to Apple Computer Inc. Additional authors include Wayne Salamon, Robert Watson, and SPARTA Inc.</p>
<p>The Basic Security Module (BSM) interface to audit records and audit event stream format were defined by Sun Microsystems.</p>
<p>This manual page was written by Tom Rhodes ⟨trhodes@FreeBSD.org⟩.</p> <h2>BUGS</h2>
<p>The FreeBSD kernel does not fully validate that the argument passed is syntactically valid BSM. Submitting invalid audit records may corrupt the audit log.</p>
