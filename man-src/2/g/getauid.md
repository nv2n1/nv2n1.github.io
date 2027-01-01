---
title: "getauid(2)"
name: "getauid"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getauid/"
description: "getauid – retrieve audit session ID"
---

<p><code>getauid</code> – retrieve audit session ID</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bsm/audit.h&gt;
int
getauid(au_id_t *auid);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>getauid</code>() system call retrieves the active audit session ID for the current process via the <var>au_id_t</var> pointed to by <var>auid</var>.</p>
<p>This system call requires an appropriate privilege to complete.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>getauid</code>() function will fail if:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>A failure occurred while data transferred from the kernel failed.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The process does not have sufficient permission to complete the operation.</dd>
</dl> <h2>SEE ALSO</h2>
<p>audit(2), auditon(2), getaudit(2), getaudit_addr(2), setaudit(2), setaudit_addr(2), setauid(2), libbsm(3)</p> <h2>HISTORY</h2>
<p>The OpenBSM implementation was created by McAfee Research, the security division of McAfee Inc., under contract to Apple Computer Inc. in 2004. It was subsequently adopted by the TrustedBSD Project as the foundation for the OpenBSM distribution.</p> <h2>AUTHORS</h2>
<p>This software was created by McAfee Research, the security research division of McAfee, Inc., under contract to Apple Computer Inc. Additional authors include Wayne Salamon, Robert Watson, and SPARTA Inc.</p>
<p>The Basic Security Module (BSM) interface to audit records and audit event stream format were defined by Sun Microsystems.</p>
<p>This manual page was written by Robert Watson ⟨rwatson@FreeBSD.org⟩.</p>
