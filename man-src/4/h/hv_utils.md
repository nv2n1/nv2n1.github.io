---
title: "hv_utils(4)"
name: "hv_utils"
section: "4"
letter: "h"
url: "/docs/linux/man/4-hv_utils/"
description: "hv_utils – Hyper-V Utilities Driver"
---

<p><code>hv_utils</code> – Hyper-V Utilities Driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in the system kernel configuration file:</p><p>device hyperv</p><h2>DESCRIPTION</h2>
<p>The <code>hv_utils</code> driver provides time keeping, shutdown and heartbeat functionality for FreeBSD guest partitions running on Hyper-V. Hyper-V is a hypervisor-based virtualization technology from Microsoft. The <code>hv_utils</code> driver is one of the core drivers required to be present in guest partitions running on Hyper-V. This driver provides the following functionalities to guest partitions:</p>
<p>(a) Time Keeping: The clock inside the guest partition will remain accurate by synchronizing to the clock on the virtualization server via Timesync service, and with the help of the pluggable time source device.</p>
<p>(b) Integrated shutdown: Guest partitions running FreeBSD can be shut down from Hyper-V Manager console by using the &quot;Shut down&quot; command.</p>
<p>(c) Heartbeat: This feature allows the virtualization server to detect whether the guest partition is running and responsive.</p> <h2>SEE ALSO</h2>
<p>hv_ata_pci_disengage(4), hv_netvsc(4), hv_storvsc(4), hv_vmbus(4)</p> <h2>HISTORY</h2>
<p>Support for <code>hv_utils</code> first appeared in FreeBSD 10.0. The driver was developed through a joint effort between Citrix Incorporated, Microsoft Corporation, and Network Appliance Incorporated.</p> <h2>AUTHORS</h2>
<p>FreeBSD support for <code>hv_utils</code> was first added by Microsoft BSD Integration Services Team &lt;<a href="mailto:bsdic@microsoft.com">bsdic@microsoft.com</a>&gt;.</p>
