---
title: "audit(4)"
name: "audit"
section: "4"
letter: "a"
url: "/docs/linux/man/4-audit/"
description: "audit – Security Event Audit"
---

<p><code>audit</code> – Security Event Audit</p> <h2>SYNOPSIS</h2>
<pre><code>options AUDIT</code></pre><h2>DESCRIPTION</h2>
<p>Security Event Audit is a facility to provide fine-grained, configurable logging of security-relevant events, and is intended to meet the requirements of the Common Criteria (CC) Common Access Protection Profile (CAPP) evaluation. The FreeBSD <code>audit</code> facility implements the de facto industry standard BSM API, file formats, and command line interface, first found in the Solaris operating system. Information on the user space implementation can be found in libbsm(3).</p>
<p>Audit support is enabled at boot, if present in the kernel, using an rc.conf(5) flag. The audit daemon, <a href="/docs/linux/man/8-auditd/">auditd</a>(8), is responsible for configuring the kernel to perform <code>audit</code>, pushing configuration data from the various audit configuration files into the kernel.</p> <h3>Audit Special Device</h3>
<p>The kernel <code>audit</code> facility provides a special device, /dev/audit, which is used by <a href="/docs/linux/man/8-auditd/">auditd</a>(8) to monitor for <code>audit</code> events, such as requests to cycle the log, low disk space conditions, and requests to terminate auditing. This device is not intended for use by applications.</p> <h3>Audit Pipe Special Devices</h3>
<p>Audit pipe special devices, discussed in auditpipe(4), provide a configurable live tracking mechanism to allow applications to tee the audit trail, as well as to configure custom preselection parameters to track users and events in a fine-grained manner.</p> <h3>DTrace Audit Provider</h3>
<p>The DTrace Audit Provider, dtaudit(4), allows D scripts to enable capture of in-kernel audit records for kernel audit event types, and then process their contents during audit commit or BSM generation.</p> <h2>SEE ALSO</h2>
<p>auditreduce(1), praudit(1), <a href="/docs/linux/man/2-audit/">audit</a>(2), <a href="/docs/linux/man/2-auditctl/">auditctl</a>(2), <a href="/docs/linux/man/2-auditon/">auditon</a>(2), <a href="/docs/linux/man/2-getaudit/">getaudit</a>(2), <a href="/docs/linux/man/2-getauid/">getauid</a>(2), <a href="/docs/linux/man/2-poll/">poll</a>(2), <a href="/docs/linux/man/2-select/">select</a>(2), <a href="/docs/linux/man/2-setaudit/">setaudit</a>(2), <a href="/docs/linux/man/2-setauid/">setauid</a>(2), libbsm(3), auditpipe(4), dtaudit(4), audit.log(5), audit_class(5), audit_control(5), audit_event(5), audit_user(5), audit_warn(5), rc.conf(5), audit(8), <a href="/docs/linux/man/8-auditd/">auditd</a>(8), auditdistd(8)</p> <h2>HISTORY</h2>
<p>The OpenBSM implementation was created by McAfee Research, the security division of McAfee Inc., under contract to Apple Computer Inc. in 2004. It was subsequently adopted by the TrustedBSD Project as the foundation for the OpenBSM distribution.</p>
<p>Support for kernel <code>audit</code> first appeared in FreeBSD 6.2.</p> <h2>AUTHORS</h2>
<p>This software was created by McAfee Research, the security research division of McAfee, Inc., under contract to Apple Computer Inc. Additional authors include Wayne Salamon, Robert Watson, and SPARTA Inc.</p>
<p>The Basic Security Module (BSM) interface to audit records and audit event stream format were defined by Sun Microsystems.</p>
<p>This manual page was written by Robert Watson &lt;<a href="mailto:rwatson@FreeBSD.org">rwatson@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The FreeBSD kernel does not fully validate that audit records submitted by user applications are syntactically valid BSM; as submission of records is limited to privileged processes, this is not a critical bug.</p>
<p>Instrumentation of auditable events in the kernel is not complete, as some system calls do not generate audit records, or generate audit records with incomplete argument information.</p>
<p>Mandatory Access Control (MAC) labels, as provided by the mac(4) facility, are not audited as part of records involving MAC decisions.</p>
<p>Currently the <code>audit</code> syscalls are not supported for jailed processes. However, if a process has <code>audit</code> session state associated with it, audit records will still be produced and a zonename token containing the jail's ID or name will be present in the audit records.</p>
