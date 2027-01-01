---
title: "cfiscsi(4)"
name: "cfiscsi"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cfiscsi/"
description: "cfiscsi – CAM Target Layer iSCSI target frontend"
---

<p><code>cfiscsi</code> – CAM Target Layer iSCSI target frontend</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device cfiscsi device ctl device iscsi</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>cfiscsi_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cfiscsi</code> subsystem provides the kernel component of an iSCSI target. The target is the iSCSI server, providing LUNs backed by local files and volumes to remote initiators. The userspace component is provided by ctld(8). <code>cfiscsi</code> is implemented as a ctl(4) frontend and uses infrastructure provided by iscsi(4).</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>kern.cam.ctl.iscsi.debug</var></dt> 
<dd>Verbosity level for log messages from the kernel part of iSCSI target. Set to 0 to disable logging or 1 to warn about potential problems. Larger values enable debugging output. Defaults to 1.</dd> 
<dt><var>kern.cam.ctl.iscsi.maxtags</var></dt> 
<dd>The number of outstanding commands to advertise to each iSCSI initiator. Current implementation is not very accurate, so do not set this below 2. Defaults to 256.</dd> 
<dt><var>kern.cam.ctl.iscsi.ping_timeout</var></dt> 
<dd>The number of seconds to wait for the iSCSI initiator to respond to a NOP-In PDU. In the event that there is no response within that time the session gets forcibly terminated. Set to 0 to disable sending NOP-In PDUs. Defaults to 5.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ctl(4), iscsi(4), ctl.conf(5), ctld(8)</p> <h2>HISTORY</h2>
<p>The <code>cfiscsi</code> subsystem first appeared in FreeBSD 10.0 as part of the ctl(4) driver. It was split off of ctl(4) in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>The <code>cfiscsi</code> subsystem was developed by Edward Tomasz Napierala &lt;<a href="mailto:trasz@FreeBSD.org">trasz@FreeBSD.org</a>&gt; under sponsorship from the FreeBSD Foundation. This manual page was written by Enji Cooper &lt;<a href="mailto:ngie@FreeBSD.org">ngie@FreeBSD.org</a>&gt;.</p>
