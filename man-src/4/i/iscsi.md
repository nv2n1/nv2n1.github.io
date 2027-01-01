---
title: "iscsi(4)"
name: "iscsi"
section: "4"
letter: "i"
url: "/docs/linux/man/4-iscsi/"
description: "iscsi – iSCSI initiator"
---

<p><code>iscsi</code> – iSCSI initiator</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in the kernel configuration file:</p><p>device iscsi</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>iscsi_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>iscsi</code> subsystem provides the kernel component of an iSCSI initiator, responsible for implementing the Full Feature Phase of the iSCSI protocol. The initiator is the iSCSI client, which connects to an iSCSI target, providing local access to a remote block device. The userland component is provided by <a href="/docs/linux/man/8-iscsid/">iscsid</a>(8) and both the kernel and userland are configured using iscsictl(8).</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>kern.iscsi.debug</var></dt> 
<dd>Verbosity level for log messages from the <code>iscsi</code> driver. Set to 0 to disable logging or 1 to warn about potential problems. Larger values enable debugging output. Defaults to 1.</dd> 
<dt><var>kern.iscsi.ping_timeout</var></dt> 
<dd>The number of seconds to wait for the target to respond to a NOP-Out PDU. In the event that there is no response within that time the session gets forcibly restarted. Set to 0 to disable sending NOP-Out PDUs. Defaults to 5.</dd> 
<dt><var>kern.iscsi.iscsid_timeout</var></dt> 
<dd>The number of seconds to wait for <a href="/docs/linux/man/8-iscsid/">iscsid</a>(8) to establish a session. After that time <code>iscsi</code> will abort and retry. Defaults to 60.</dd> 
<dt><var>kern.iscsi.login_timeout</var></dt> 
<dd>The number of seconds to wait for a login attempt to succeed. After that time <code>iscsi</code> will abort and retry. Defaults to 60.</dd> 
<dt><var>kern.iscsi.maxtags</var></dt> 
<dd>The maximum number of outstanding IO requests. Defaults to 255.</dd> 
<dt><var>kern.iscsi.fail_on_disconnection</var></dt> 
<dd>Controls the behavior after an iSCSI connection has been dropped due to network problems. When set to 1, a dropped connection causes the iSCSI device nodes to be destroyed. After reconnecting, they will be created again. By default, the device nodes are left intact. While the connection is down all input/output operations are suspended, to be retried after the connection is reestablished.</dd>
</dl> <h2>SEE ALSO</h2>
<p>iser(4), iscsi.conf(5), iscsictl(8), <a href="/docs/linux/man/8-iscsid/">iscsid</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>iscsi</code> subsystem first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>iscsi</code> subsystem was developed by Edward Tomasz Napierala &lt;<a href="mailto:trasz@FreeBSD.org">trasz@FreeBSD.org</a>&gt; under sponsorship from the FreeBSD Foundation.</p>
