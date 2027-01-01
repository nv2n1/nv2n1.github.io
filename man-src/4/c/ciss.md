---
title: "ciss(4)"
name: "ciss"
section: "4"
letter: "c"
url: "/docs/linux/man/4-ciss/"
description: "ciss – Common Interface for SCSI-3 Support driver"
---

<p><code>ciss</code> – Common Interface for SCSI-3 Support driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device ciss</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ciss_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ciss</code> driver claims to provide a common interface between generic SCSI transports and intelligent host adapters.</p>
<p>The <code>ciss</code> driver supports <i>CISS</i> as defined in the document entitled CISS Command Interface for SCSI-3 Support Open Specification, Version 1.04, Valence Number 1, dated 2000/11/27, produced by Compaq Computer Corporation.</p>
<p>We provide a shim layer between the <code>ciss</code> interface and CAM(4), offloading most of the queueing and being-a-disk chores onto CAM. Entry to the driver is via the PCI bus attachment <code>ciss_probe</code>(), <code>ciss_attach</code>(), etc. and via the CAM interface <code>ciss_cam_action</code>(), and <code>ciss_cam_poll</code>(). The Compaq <code>ciss</code> adapters require faked responses to get reasonable behavior out of them. In addition, the <code>ciss</code> command set is by no means adequate to support the functionality of a RAID controller, and thus the supported Compaq adapters utilize portions of the control protocol from earlier Compaq adapter families.</p>
<p>Currently <code>ciss</code> supports the “simple” and “performant” transport layer.</p>
<p>Non-disk devices (such as internal DATs and devices attached to the external SCSI bus) are supported as normal CAM devices provided that they are exported by the controller firmware and are not marked as being masked. Masked devices can be exposed by setting the <var>hw.ciss.expose_hidden_physical</var> tunable to non-zero at boot time. Direct Access devices (such as disk drives) are only exposed as pass(4) devices. Hot-insertion and removal of devices is supported and notification messages will be reported to the console and logs.</p>
<p>The problem which adapter freezes with the message “ADAPTER HEARTBEAT FAILED” might be solved by updating the firmware and/or setting the <var>hw.ciss.nop_message_heartbeat</var> tunable to non-zero at boot time.</p> <h2>HARDWARE</h2>
<p>Controllers supported by the <code>ciss</code> driver include:</p>

<ul> <li>Compaq Smart Array 5300 (simple mode only)</li> <li>Compaq Smart Array 532</li> <li>Compaq Smart Array 5i</li> <li>HP Smart Array 5312</li> <li>HP Smart Array 6i</li> <li>HP Smart Array 641</li> <li>HP Smart Array 642</li> <li>HP Smart Array 6400</li> <li>HP Smart Array 6400 EM</li> <li>HP Smart Array E200</li> <li>HP Smart Array E200i</li> <li>HP Smart Array P212</li> <li>HP Smart Array P220i</li> <li>HP Smart Array P222</li> <li>HP Smart Array P230i</li> <li>HP Smart Array P400</li> <li>HP Smart Array P400i</li> <li>HP Smart Array P410</li> <li>HP Smart Array P410i</li> <li>HP Smart Array P411</li> <li>HP Smart Array P420</li> <li>HP Smart Array P420i</li> <li>HP Smart Array P421</li> <li>HP Smart Array P430</li> <li>HP Smart Array P430i</li> <li>HP Smart Array P431</li> <li>HP Smart Array P530</li> <li>HP Smart Array P531</li> <li>HP Smart Array P600</li> <li>HP Smart Array P721m</li> <li>HP Smart Array P731m</li> <li>HP Smart Array P800</li> <li>HP Smart Array P812</li> <li>HP Smart Array P830</li> <li>HP Smart Array P830i</li> <li>HP Modular Smart Array 20 (MSA20)</li> <li>HP Modular Smart Array 500 (MSA500)</li>
</ul> <h2>SEE ALSO</h2>
<p>cam(4), pass(4), xpt(4), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), camcontrol(8)</p>
<p><cite>CISS Command Interface for SCSI-3 Support Open Specification, Version 1.04, Valence Number 1, Compaq Computer Corporation, 2000/11/27.</cite></p> <h2>AUTHORS</h2>
<p>The <code>ciss</code> driver was written by Mike Smith &lt;<a href="mailto:msmith@FreeBSD.org">msmith@FreeBSD.org</a>&gt;.</p>
<p>This manual page is based on his comments and was written by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt;.</p>
