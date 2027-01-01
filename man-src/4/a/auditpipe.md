---
title: "auditpipe(4)"
name: "auditpipe"
section: "4"
letter: "a"
url: "/docs/linux/man/4-auditpipe/"
description: "auditpipe – pseudo-device for live audit event tracking"
---

<p><code>auditpipe</code> – pseudo-device for live audit event tracking</p> <h2>SYNOPSIS</h2>
<pre><code>options AUDIT</code></pre><h2>DESCRIPTION</h2>
<p>While audit trail files generated with audit(4) and maintained by <a href="/docs/linux/man/8-auditd/">auditd</a>(8) provide a reliable long-term store for audit log information, current log files are owned by the audit daemon until terminated making them somewhat unwieldy for live monitoring applications such as host-based intrusion detection. For example, the log may be cycled and new records written to a new file without notice to applications that may be accessing the file.</p>
<p>The audit facility provides an audit pipe facility for applications requiring direct access to live BSM audit data for the purposes of real-time monitoring. Audit pipes are available via a clonable special device, /dev/auditpipe, subject to the permissions on the device node, and provide a &quot;tee&quot; of the audit event stream. As the device is clonable, more than one instance of the device may be opened at a time; each device instance will provide independent access to all records.</p>
<p>The audit pipe device provides discrete BSM audit records; if the read buffer passed by the application is too small to hold the next record in the sequence, it will be dropped. Unlike audit data written to the audit trail, the reliability of record delivery is not guaranteed. In particular, when an audit pipe queue fills, records will be dropped. Audit pipe devices are blocking by default, but support non-blocking I/O, asynchronous I/O using <code>SIGIO</code>, and polled operation via <a href="/docs/linux/man/2-select/">select</a>(2) and <a href="/docs/linux/man/2-poll/">poll</a>(2).</p>
<p>Applications may choose to track the global audit trail, or configure local preselection parameters independent of the global audit trail parameters.</p> <h3>Audit Pipe Queue Ioctls</h3>
<p>The following ioctls retrieve and set various audit pipe record queue properties:</p>
<dl> 
<dt><code>AUDITPIPE_GET_QLEN</code></dt> 
<dd>Query the current number of records available for reading on the pipe.</dd> 
<dt><code>AUDITPIPE_GET_QLIMIT</code></dt> 
<dd>Retrieve the current maximum number of records that may be queued for reading on the pipe.</dd> 
<dt><code>AUDITPIPE_SET_QLIMIT</code></dt> 
<dd>Set the current maximum number of records that may be queued for reading on the pipe. The new limit must fall between the queue limit minimum and queue limit maximum queryable using the following two ioctls.</dd> 
<dt><code>AUDITPIPE_GET_QLIMIT_MIN</code></dt> 
<dd>Query the lowest possible maximum number of records that may be queued for reading on the pipe.</dd> 
<dt><code>AUDITPIPE_GET_QLIMIT_MAX</code></dt> 
<dd>Query the highest possible maximum number of records that may be queued for reading on the pipe.</dd> 
<dt><code>AUDITPIPE_FLUSH</code></dt> 
<dd>Flush all outstanding records on the audit pipe; useful after setting initial preselection properties to delete records queued during the configuration process which may not match the interests of the user process.</dd> 
<dt><code>AUDITPIPE_GET_MAXAUDITDATA</code></dt> 
<dd>Query the maximum size of an audit record, which is a useful minimum size for a user space buffer intended to hold audit records read from the audit pipe.</dd>
</dl> <h3>Audit Pipe Preselection Mode Ioctls</h3>
<p>By default, the audit pipe facility configures pipes to present records matched by the system-wide audit trail, configured by <a href="/docs/linux/man/8-auditd/">auditd</a>(8). However, the preselection mechanism for audit pipes can be configured using alternative criteria, including pipe-local flags and naflags settings, as well as auid-specific selection masks. This allows applications to track events not captured in the global audit trail, as well as limit records presented to those of specific interest to the application.</p>
<p>The following ioctls configure the preselection mode on an audit pipe:</p>
<dl> 
<dt><code>AUDITPIPE_GET_PRESELECT_MODE</code></dt> 
<dd>Return the current preselect mode on the audit pipe. The ioctl argument should be of type <var>int</var>.</dd> 
<dt><code>AUDITPIPE_SET_PRESELECT_MODE</code></dt> 
<dd>Set the current preselection mode on the audit pipe. The ioctl argument should be of type <var>int</var>.</dd>
</dl>
<p>Possible preselection mode values are:</p>
<dl> 
<dt><code>AUDITPIPE_PRESELECT_MODE_TRAIL</code></dt> 
<dd>Use the global audit trail preselection parameters to select records for the audit pipe.</dd> 
<dt><code>AUDITPIPE_PRESELECT_MODE_LOCAL</code></dt> 
<dd>Use local audit pipe preselection; this model is similar to the global audit trail configuration model, consisting of global flags and naflags parameters, as well as a set of per-auid masks. These parameters are configured using further ioctls.</dd>
</dl>
<p>After changing the audit pipe preselection mode, records selected under earlier preselection configuration may still be in the audit pipe queue. The application may flush the current record queue after changing the configuration to remove possibly undesired records.</p> <h3>Audit Pipe Local Preselection Mode Ioctls</h3>
<p>The following ioctls configure the preselection parameters used when an audit pipe is configured for the <code>AUDITPIPE_PRESELECT_MODE_LOCAL</code> preselection mode.</p>
<dl> 
<dt><code>AUDITPIPE_GET_PRESELECT_FLAGS</code></dt> 
<dd>Retrieve the current default preselection flags for attributable events on the pipe. These flags correspond to the <var>flags</var> field in audit_control(5). The ioctl argument should be of type <var>au_mask_t</var>.</dd> 
<dt><code>AUDITPIPE_SET_PRESELECT_FLAGS</code></dt> 
<dd>Set the current default preselection flags for attributable events on the pipe. These flags correspond to the <var>flags</var> field in audit_control(5). The ioctl argument should be of type <var>au_mask_t</var>.</dd> 
<dt><code>AUDITPIPE_GET_PRESELECT_NAFLAGS</code></dt> 
<dd>Retrieve the current default preselection flags for non-attributable events on the pipe. These flags correspond to the <var>naflags</var> field in audit_control(5). The ioctl argument should be of type <var>au_mask_t</var>.</dd> 
<dt><code>AUDITPIPE_SET_PRESELECT_NAFLAGS</code></dt> 
<dd>Set the current default preselection flags for non-attributable events on the pipe. These flags correspond to the <var>naflags</var> field in audit_control(5). The ioctl argument should be of type <var>au_mask_t</var>.</dd> 
<dt><code>AUDITPIPE_GET_PRESELECT_AUID</code></dt> 
<dd>Query the current preselection masks for a specific auid on the pipe. The ioctl argument should be of type <var>struct auditpipe_ioctl_preselect</var>. The auid to query is specified via the <var>ap_auid</var> field of type <var>au_id_t</var>; the mask will be returned via <var>ap_mask</var> of type <var>au_mask_t</var>.</dd> 
<dt><code>AUDITPIPE_SET_PRESELECT_AUID</code></dt> 
<dd>Set the current preselection masks for a specific auid on the pipe. Arguments are identical to <code>AUDITPIPE_GET_PRESELECT_AUID</code>, except that the caller should properly initialize the <var>ap_mask</var> field to hold the desired preselection mask.</dd> 
<dt><code>AUDITPIPE_DELETE_PRESELECT_AUID</code></dt> 
<dd>Delete the current preselection mask for a specific auid on the pipe. Once called, events associated with the specified auid will use the default flags mask. The ioctl argument should be of type <var>au_id_t</var>.</dd> 
<dt><code>AUDITPIPE_FLUSH_PRESELECT_AUID</code></dt> 
<dd>Delete all auid specific preselection specifications.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The praudit(1) utility may be directly executed on /dev/auditpipe to review the default audit trail.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-poll/">poll</a>(2), <a href="/docs/linux/man/2-select/">select</a>(2), audit(4), dtaudit(4), audit_control(5), audit(8), <a href="/docs/linux/man/8-auditd/">auditd</a>(8)</p> <h2>HISTORY</h2>
<p>The OpenBSM implementation was created by McAfee Research, the security division of McAfee Inc., under contract to Apple Computer Inc. in 2004. It was subsequently adopted by the TrustedBSD Project as the foundation for the OpenBSM distribution.</p>
<p>Support for kernel audit first appeared in FreeBSD 6.2.</p> <h2>AUTHORS</h2>
<p>The audit pipe facility was designed and implemented by Robert Watson &lt;<a href="mailto:rwatson@FreeBSD.org">rwatson@FreeBSD.org</a>&gt;.</p>
<p>The Basic Security Module (BSM) interface to audit records and audit event stream format were defined by Sun Microsystems.</p> <h2>BUGS</h2>
<p>See the audit(4) manual page for information on audit-related bugs and limitations.</p>
<p>The configurable preselection mechanism mirrors the selection model present for the global audit trail. It might be desirable to provide a more flexible selection model.</p>
<p>The per-pipe audit event queue is fifo, with drops occurring if either the user thread provides in sufficient for the record on the queue head, or on enqueue if there is insufficient room. It might be desirable to support partial reads of records, which would be more compatible with buffered I/O as implemented in system libraries, and to allow applications to select which records are dropped, possibly in the style of preselection.</p>
