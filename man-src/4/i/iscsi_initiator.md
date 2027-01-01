---
title: "iscsi_initiator(4)"
name: "iscsi_initiator"
section: "4"
letter: "i"
url: "/docs/linux/man/4-iscsi_initiator/"
description: "iscsi_initiator – kernel driver for the iSCSI protocol"
---

<p><code>iscsi_initiator</code> – kernel driver for the iSCSI protocol</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device iscsi_initiator</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>iscsi_initiator_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This driver, along with its userspace counterpart iscontrol(8), is obsolete. Users are advised to use iscsi(4) instead.</p>
<p>The <code>iscsi_initiator</code> implements the kernel side of the Internet SCSI (iSCSI) network protocol standard, the userland companion is iscontrol(8), and permits access to remote <i>virtual</i> SCSI devices via cam(4).</p> <h2>SYSCTL VARIABLES</h2>
<dl> 
<dt><var>debug.iscsi_initiator</var></dt> 
<dd>set the debug-level, 0 means no debugging, 9 for maximum.</dd> 
<dt><var>net.iscsi.isid</var></dt> 
<dd>the initiator part of the Session Identifier.</dd> 
<dt><var>kern.cam.cam_srch_hi=1</var></dt> 
<dd>allow search above LUN 7 for SCSI3 and greater devices.</dd> 
<dt>the following are informative only:</dt> <dd style="width: auto;"> </dd> 
<dt><var>net.iscsi.driver_version</var></dt> 
<dd>the current version of the driver.</dd> 
<dt><var>net.iscsi.sessions</var></dt> 
<dd>the number of current active sessions.</dd> 
<dt><var>net.iscsi.n.targetname</var></dt> 
<dd>is the targe name of session <i>n</i>.</dd> 
<dt><var>net.iscsi.n.targeaddress</var></dt> 
<dd>is the IP address of the target of session <i>n</i>.</dd> 
<dt><var>net.iscsi.n.stats</var></dt> 
<dd>are some statistics for session <i>n</i></dd> 
<dt><var>net.iscsi.n.pid</var></dt> 
<dd>is the <i>process id</i> of the userland side of session <i>n</i>, see iscontrol(8).</dd>
</dl> <h2>FILES</h2>
<p>The <code>iscsi_initiator</code> driver creates the following:</p>

<dl> 
<dt>/dev/iscsi</dt> 
<dd>used to create new sessions.</dd> 
<dt>/dev/iscsi%d</dt> 
<dd>for each new session.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cam(4), camcontrol(8), iscontrol(8)</p> <h2>STANDARDS</h2>
<p>iSCSI RFC 3720</p> <h2>AUTHORS</h2>
<p>This software was written by Daniel Braniss &lt;<a href="mailto:danny@cs.huji.ac.il">danny@cs.huji.ac.il</a>&gt;</p> <h2>BUGS</h2>
<p>The lun discovery method is old-fashioned.</p>
