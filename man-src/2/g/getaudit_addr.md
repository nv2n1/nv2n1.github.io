---
title: "getaudit_addr(2)"
name: "getaudit_addr"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getaudit_addr/"
description: "getaudit, getaudit_addr – retrieve audit session state"
---

<p><code>getaudit</code>, <code>getaudit_addr</code> – retrieve audit session state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bsm/audit.h&gt;
int
getaudit(auditinfo_t *auditinfo);
int
getaudit_addr(auditinfo_addr_t *auditinfo_addr, u_int length);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>getaudit</code>() system call retrieves the active audit session state for the current process via the <var>auditinfo_t</var> pointed to by <var>auditinfo</var>. The <code>getaudit_addr</code>() system call retrieves extended state via <var>auditinfo_addr</var> and <var>length</var>.</p>
<p>The <var>auditinfo_t</var> data structure is defined as follows:</p> <pre>struct auditinfo {
	au_id_t        ai_auid;         /* Audit user ID */
	au_mask_t      ai_mask;         /* Audit masks */
	au_tid_t       ai_termid;       /* Terminal ID */
	au_asid_t      ai_asid;         /* Audit session ID */
};
typedef struct auditinfo        auditinfo_t;</pre> <p>The <var>ai_auid</var> variable contains the audit identifier which is recorded in the audit log for each event the process caused.</p>
<p>The <var>au_mask_t</var> data structure defines the bit mask for auditing successful and failed events out of the predefined list of event classes. It is defined as follows:</p> <pre>struct au_mask {
	unsigned int    am_success;     /* success bits */
	unsigned int    am_failure;     /* failure bits */
};
typedef struct au_mask  au_mask_t;</pre> <p>The <var>au_termid_t</var> data structure defines the Terminal ID recorded with every event caused by the process. It is defined as follows:</p> <pre>struct au_tid {
	dev_t           port;
	u_int32_t       machine;
};
typedef struct au_tid   au_tid_t;</pre> <p>The <var>ai_asid</var> variable contains the audit session ID which is recorded with every event caused by the process.</p>
<p>The <code>getaudit_addr</code>() system call uses the expanded <var>auditinfo_addr_t</var> data structure and supports Terminal IDs with larger addresses such as those used in IP version 6. It is defined as follows:</p> <pre>struct auditinfo_addr {
	au_id_t         ai_auid;        /* Audit user ID. */
	au_mask_t       ai_mask;        /* Audit masks. */
	au_tid_addr_t   ai_termid;      /* Terminal ID. */
	au_asid_t       ai_asid;        /* Audit session ID. */
};
typedef struct auditinfo_addr   auditinfo_addr_t;</pre> <p>The <var>au_tid_addr_t</var> data structure which includes a larger address storage field and an additional field with the type of address stored:</p> <pre>struct au_tid_addr {
	dev_t           at_port;
	u_int32_t       at_type;
	u_int32_t       at_addr[4];
};
typedef struct au_tid_addr      au_tid_addr_t;</pre> <p>These system calls require an appropriate privilege to complete.</p> <h2>RETURN VALUES</h2>
<p>The <code>getaudit</code>() and <code>getaudit_addr</code>() functions return the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>getaudit</code>() function will fail if:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>A failure occurred while data transferred to or from the kernel failed.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Illegal argument was passed by a system call.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The process does not have sufficient permission to complete the operation.</dd> 
<dt>[<code>EOVERFLOW</code>]</dt> 
<dd>The <var>length</var> argument indicates an overflow condition will occur.</dd> 
<dt>[<code>E2BIG</code>]</dt> 
<dd>The address is too big and, therefore, <code>getaudit_addr</code>() should be used instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p>audit(2), auditon(2), getauid(2), setaudit(2), setauid(2), libbsm(3)</p> <h2>HISTORY</h2>
<p>The OpenBSM implementation was created by McAfee Research, the security division of McAfee Inc., under contract to Apple Computer Inc. in 2004. It was subsequently adopted by the TrustedBSD Project as the foundation for the OpenBSM distribution.</p> <h2>AUTHORS</h2>
<p>This software was created by McAfee Research, the security research division of McAfee, Inc., under contract to Apple Computer Inc. Additional authors include Wayne Salamon, Robert Watson, and SPARTA Inc.</p>
<p>The Basic Security Module (BSM) interface to audit records and audit event stream format were defined by Sun Microsystems.</p>
<p>This manual page was written by Robert Watson ⟨rwatson@FreeBSD.org⟩.</p>
