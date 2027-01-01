---
title: "hv_kvp(4)"
name: "hv_kvp"
section: "4"
letter: "h"
url: "/docs/linux/man/4-hv_kvp/"
description: "hv_kvp – Hyper-V Key Value Pair Driver"
---

<p><code>hv_kvp</code> – Hyper-V Key Value Pair Driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in the system kernel configuration file:</p><p>device hyperv</p><h2>DESCRIPTION</h2>
<p>The <code>hv_kvp</code> driver provides the ability to store, retrieve, modify and delete key value pairs for FreeBSD guest partitions running on Hyper-V. Hyper-V allows administrators to store custom metadata in the form of key value pairs inside the FreeBSD guest partition. Administrators can use Windows Powershell scripts to add, read, modify and delete such key value pairs.</p>
<p>The driver is bare bones and merely forwards requests to its counterpart user mode daemon, hv_kvp_daemon(8). The daemon maintains pools of key value pairs and does the actual metadata management.</p>
<p>The same driver and daemon combination are also used to set and get IP addresses from a FreeBSD guest.</p>
<p>The set functionality is particularly useful when the FreeBSD guest is assigned a static IP address and is failed over from one Hyper-V host to another. After failover, Hyper-V uses the set IP functionality to automatically update the FreeBSD guest's IP address to its original static value.</p>
<p>On the other hand, the get IP functionality is used to update the guest IP address in the Hyper-V management console window.</p> <h2>SEE ALSO</h2>
<p>hv_ata_pci_disengage(4), hv_netvsc(4), hv_storvsc(4), hv_utils(4), hv_vmbus(4), hv_kvp_daemon(8)</p> <h2>HISTORY</h2>
<p>Support for <code>hv_kvp</code> first appeared in FreeBSD 10.0. The driver was developed through a joint effort between Citrix Incorporated, Microsoft Corporation and Network Appliance Incorporated.</p> <h2>AUTHORS</h2>
<p>FreeBSD support for <code>hv_kvp</code> was first added by Microsoft BSD Integration Services Team &lt;<a href="mailto:bsdic@microsoft.com">bsdic@microsoft.com</a>&gt;.</p>
