---
title: "auditon(2)"
name: "auditon"
section: "2"
letter: "a"
url: "/docs/linux/man/2-auditon/"
description: "auditon – configure system audit parameters"
---

<p><code>auditon</code> – configure system audit parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bsm/audit.h&gt;
int
auditon(int cmd, void *data, u_int length);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>auditon</code>() system call is used to manipulate various audit control operations. The <var>data</var> argument should point to a structure whose type depends on the command. The <var>length</var> argument specifies the size of <var>*data</var> in bytes. The <var>cmd</var> argument may be any of the following:</p>
<dl> 
<dt><code>A_SETPOLICY</code></dt> 
<dd>Set audit policy flags. The <var>data</var> argument must point to a <var>int</var> value set to one or more the following audit policy control values bitwise OR'ed together: <code>AUDIT_CNT</code>, <code>AUDIT_AHLT</code>, <code>AUDIT_ARGV</code>, and <code>AUDIT_ARGE</code>. If <code>AUDIT_CNT is set, the system will continue even if it becomes low</code> on space and discontinue logging events until the low space condition is remedied. If it is not set, audited events will block until the low space condition is remedied. Unaudited events, however, are unaffected. If <code>AUDIT_AHLT is set, a</code> panic(9) if it cannot write an event to the global audit log file. If <code>AUDIT_ARGV</code> is set, then the argument list passed to the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call will be audited. If <code>AUDIT_ARGE</code> is set, then the environment variables passed to the <a href="/docs/linux/man/2-execve/">execve</a>(2) system call will be audited. The default policy is none of the audit policy control flags set.</dd> 
<dt><code>A_SETKAUDIT</code></dt> 
<dd>Set the host information. The <var>data</var> argument must point to a <var>auditinfo_addr_t</var> structure containing the host IP address information. After setting, audit records that are created as a result of kernel events will contain this information.</dd> 
<dt><code>A_SETKMASK</code></dt> 
<dd>Set the kernel preselection masks (success and failure). The <var>data</var> argument must point to a <var>au_mask_t</var> structure containing the mask values as defined in <code>&lt;bsm/audit.h&gt;</code>. These masks are used for non-attributable audit event preselection. The field <var>am_success</var> specifies which classes of successful audit events are to be logged to the audit trail. The field <var>am_failure</var> specifies which classes of failed audit events are to be logged. The value of both fields is the bitwise OR'ing of the audit event classes specified in <var>bsm/audit.h</var>. The various audit classes are described more fully in audit_class(5).</dd> 
<dt><code>A_SETQCTRL</code></dt> 
<dd>Set kernel audit queue parameters. The <var>data</var> argument must point to a <var>au_qctrl_t</var> structure (defined in <code>&lt;bsm/audit.h&gt;</code>) containing the kernel audit queue control settings: <var>aq_hiwater</var>, <var>aq_lowater</var>, <var>aq_bufsz</var>, <var>aq_delay</var>, and <var>aq_minfree</var>. The field <var>aq_hiwater</var> defines the maximum number of audit record entries in the queue used to store the audit records ready for delivery to disk. New records are inserted at the tail of the queue and removed from the head. For new records which would exceed the high water mark, the calling thread is inserted into the wait queue, waiting for the audit queue to have enough space available as defined with the field <var>aq_lowater</var>. The field <var>aq_bufsz</var> defines the maximum length of the audit record that can be supplied with audit(2). The field <var>aq_delay</var> is unused. The field <var>aq_minfree</var> specifies the minimum amount of free blocks on the disk device used to store audit records. If the value of free blocks falls below the configured minimum amount, the kernel informs the audit daemon about low disk space. The value is to be specified in percent of free file system blocks. A value of 0 results in a disabling of the check. The default and maximum values (default/maximum) for the audit queue control parameters are:  <table> <tr> <td>aq_hiwater</td> <td>100/10000 (audit records)</td> </tr> <tr> <td>aq_lowater</td> <td>10/aq_hiwater (audit records)</td> </tr> <tr> <td>aq_bufsz</td> <td>32767/1048576 (bytes)</td> </tr> <tr> <td>aq_delay</td> <td>(Not currently used.)</td> </tr> </table> </dd> 
<dt><code>A_SETSTAT</code></dt> 
<dd>Return <code>ENOSYS</code>. (Not implemented.)</dd> 
<dt><code>A_SETUMASK</code></dt> 
<dd>Return <code>ENOSYS</code>. (Not implemented.)</dd> 
<dt><code>A_SETSMASK</code></dt> 
<dd>Return <code>ENOSYS</code>. (Not implemented.)</dd> 
<dt><code>A_SETCOND</code></dt> 
<dd>Set the current auditing condition. The <var>data</var> argument must point to a <var>int</var> value containing the new audit condition, one of <code>AUC_AUDITING</code>, <code>AUC_NOAUDIT</code>, or <code>AUC_DISABLED</code>. If <code>AUC_NOAUDIT</code> is set, then auditing is temporarily suspended. If <code>AUC_AUDITING</code> is set, auditing is resumed. If <code>AUC_DISABLED</code> is set, the auditing system will shutdown, draining all audit records and closing out the audit trail file.</dd> 
<dt><code>A_SETCLASS</code></dt> 
<dd>Set the event class preselection mask for an audit event. The <var>data</var> argument must point to a <var>au_evclass_map_t</var> structure containing the audit event and mask. The field <var>ec_number</var> is the audit event and <var>ec_class</var> is the audit class mask. See audit_event(5) for more information on audit event to class mapping.</dd> 
<dt><code>A_SETPMASK</code></dt> 
<dd>Set the preselection masks for a process. The <var>data</var> argument must point to a <var>auditpinfo_t</var> structure that contains the given process's audit preselection masks for both success and failure. The field <var>ap_pid</var> is the process id of the target process. The field <var>ap_mask</var> must point to a <var>au_mask_t</var> structure which holds the preselection masks as described in the <code>A_SETKMASK</code> section above.</dd> 
<dt><code>A_SETFSIZE</code></dt> 
<dd>Set the maximum size of the audit log file. The <var>data</var> argument must point to a <var>au_fstat_t</var> structure with the <var>af_filesz</var> field set to the maximum audit log file size. A value of 0 indicates no limit to the size.</dd> 
<dt><code>A_GETCLASS</code></dt> 
<dd>Return the event to class mapping for the designated audit event. The <var>data</var> argument must point to a <var>au_evclass_map_t</var> structure. See the <code>A_SETCLASS</code> section above for more information.</dd> 
<dt><code>A_GETKAUDIT</code></dt> 
<dd>Get the current host information. The <var>data</var> argument must point to a <var>auditinfo_addr_t</var> structure.</dd> 
<dt><code>A_GETPINFO</code></dt> 
<dd>Return the audit settings for a process. The <var>data</var> argument must point to a <var>auditpinfo_t</var> structure which will be set to contain <var>ap_auid</var> (the audit ID), <var>ap_mask</var> (the preselection mask), <var>ap_termid</var> (the terminal ID), and <var>ap_asid</var> (the audit session ID) of the given target process. The process ID of the target process is passed into the kernel using the <var>ap_pid</var> field. See the section <code>A_SETPMASK</code> above and getaudit(2) for more information.</dd> 
<dt><code>A_GETPINFO_ADDR</code></dt> 
<dd>Return the extended audit settings for a process. The <var>data</var> argument must point to a <var>auditpinfo_addr_t</var> structure which is similar to the <var>auditpinfo_t</var> structure described above. The exception is the <var>ap_termid</var> (the terminal ID) field which points to a <var>au_tid_addr_t</var> structure can hold much a larger terminal address and an address type. The process ID of the target process is passed into the kernel using the <var>ap_pid</var> field. See the section <code>A_SETPMASK</code> above and getaudit(2) for more information.</dd> 
<dt><code>A_GETSINFO_ADDR</code></dt> 
<dd>Return the extended audit settings for a session. The <var>data</var> argument must point to a <var>auditinfo_addr_t</var> structure. The audit session ID of the target session is passed into the kernel using the <var>ai_asid</var> field. See getaudit_addr(2) for more information about the <var>auditinfo_addr_t</var> structure.</dd> 
<dt><code>A_GETKMASK</code></dt> 
<dd>Return the current kernel preselection masks. The <var>data</var> argument must point to a <var>au_mask_t</var> structure which will be set to the current kernel preselection masks for non-attributable events.</dd> 
<dt><code>A_GETPOLICY</code></dt> 
<dd>Return the current audit policy setting. The <var>data</var> argument must point to a <var>int</var> value which will be set to one of the current audit policy flags. The audit policy flags are described in the <code>A_SETPOLICY</code> section above.</dd> 
<dt><code>A_GETQCTRL</code></dt> 
<dd>Return the current kernel audit queue control parameters. The <var>data</var> argument must point to a <var>au_qctrl_t</var> structure which will be set to the current kernel audit queue control parameters. See the <code>A_SETQCTL</code> section above for more information.</dd> 
<dt><code>A_GETFSIZE</code></dt> 
<dd>Returns the maximum size of the audit log file. The <var>data</var> argument must point to a <var>au_fstat_t</var> structure. The <var>af_filesz</var> field will be set to the maximum audit log file size. A value of 0 indicates no limit to the size. The <var>af_currsz</var> field will be set to the current audit log file size.</dd> 
<dt><code>A_GETCWD</code></dt> 
<dd>Return <code>ENOSYS</code>. (Not implemented.)</dd> 
<dt><code>A_GETCAR</code></dt> 
<dd>Return <code>ENOSYS</code>. (Not implemented.)</dd> 
<dt><code>A_GETSTAT</code></dt> 
<dd>Return <code>ENOSYS</code>. (Not implemented.)</dd> 
<dt><code>A_GETCOND</code></dt> 
<dd>Return the current auditing condition. The <var>data</var> argument must point to a <var>int</var> value which will be set to the current audit condition, one of <code>AUC_AUDITING</code>, <code>AUC_NOAUDIT</code> or <code>AUC_DISABLED</code>. See the <code>A_SETCOND</code> section above for more information.</dd> 
<dt><code>A_SENDTRIGGER</code></dt> 
<dd>Send a trigger to the audit daemon. The <var>data</var> argument must point to a <var>int</var> value set to one of the acceptable trigger values: <code>AUDIT_TRIGGER_LOW_SPACE</code> (low disk space where the audit log resides), <code>AUDIT_TRIGGER_OPEN_NEW</code> (open a new audit log file), <code>AUDIT_TRIGGER_READ_FILE</code> (read the audit_control file), <code>AUDIT_TRIGGER_CLOSE_AND_DIE</code> (close the current log file and exit), <code>AUDIT_TRIGGER_NO_SPACE</code> (no disk space left for audit log file). <code>AUDIT_TRIGGER_ROTATE_USER</code> (request audit log file rotation). <code>AUDIT_TRIGGER_INITIALIZE</code> (initialize audit subsystem for Mac OS X only). or <code>AUDIT_TRIGGER_EXPIRE_TRAILS</code> (request audit log file expiration).</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>auditon</code>() function will fail if:</p>
<dl> 
<dt>[<code>ENOSYS</code>]</dt> 
<dd>Returned by options not yet implemented.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>A failure occurred while data transferred to or from the kernel failed.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>Illegal argument was passed by a system call.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The process does not have sufficient permission to complete the operation.</dd>
</dl>
<p>The <code>A_SENDTRIGGER</code> command is specific to the FreeBSD and Mac OS X implementations, and is not present in Solaris.</p> <h2>SEE ALSO</h2>
<p>audit(2), auditctl(2), getaudit(2), getaudit_addr(2), getauid(2), setaudit(2), setaudit_addr(2), setauid(2), libbsm(3)</p> <h2>HISTORY</h2>
<p>The OpenBSM implementation was created by McAfee Research, the security division of McAfee Inc., under contract to Apple Computer Inc. in 2004. It was subsequently adopted by the TrustedBSD Project as the foundation for the OpenBSM distribution.</p> <h2>AUTHORS</h2>
<p>This software was created by McAfee Research, the security research division of McAfee, Inc., under contract to Apple Computer Inc. Additional authors include Wayne Salamon, Robert Watson, and SPARTA Inc.</p>
<p>The Basic Security Module (BSM) interface to audit records and audit event stream format were defined by Sun Microsystems.</p>
<p>This manual page was written by Tom Rhodes ⟨trhodes@FreeBSD.org⟩, Robert Watson ⟨rwatson@FreeBSD.org⟩, and Wayne Salamon ⟨wsalamon@FreeBSD.org⟩.</p>
