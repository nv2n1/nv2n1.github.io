---
title: "hv_netvsc(4)"
name: "hv_netvsc"
section: "4"
letter: "h"
url: "/docs/linux/man/4-hv_netvsc/"
description: "hv_netvsc – Hyper-V Network Virtual Service Consumer"
---

<p><code>hv_netvsc</code> – Hyper-V Network Virtual Service Consumer</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in the system kernel configuration file:</p><p>device hyperv</p><h2>DESCRIPTION</h2>
<p>The <code>hv_netvsc</code> driver implements the virtual network device for FreeBSD guest partitions running on Hyper-V. FreeBSD guest partitions running on Hyper-V do not have direct access to network devices attached to the Hyper-V server. Although a FreeBSD guest can access network devices using Hyper-V's full emulation mode, the performance in this mode tends to be unsatisfactory.</p>
<p>To counter the above issues, the <code>hv_netvsc</code> driver implements a network Virtual Service Consumer (VSC) that relays network requests from the guest partition to the network Virtual Service Provider (VSP) hosted in the root partition using the high performance data exchange infrastructure provided by hv_vmbus(4) driver. The VSP in the root partition then forwards the network related requests to the physical network card.</p> <h2>SEE ALSO</h2>
<p>hv_ata_pci_disengage(4), hv_storvsc(4), hv_utils(4), hv_vmbus(4)</p> <h2>HISTORY</h2>
<p>Support for <code>hv_netvsc</code> first appeared in FreeBSD 10.0. The driver was developed through a joint effort between Citrix Incorporated, Microsoft Corporation, and Network Appliance Incorporated.</p> <h2>AUTHORS</h2>
<p>FreeBSD support for <code>hv_netvsc</code> was first added by Microsoft BSD Integration Services Team &lt;<a href="mailto:bsdic@microsoft.com">bsdic@microsoft.com</a>&gt;.</p>
