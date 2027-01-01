---
title: "virtio(4)"
name: "virtio"
section: "4"
letter: "v"
url: "/docs/linux/man/4-virtio/"
description: "virtio – VirtIO Device Support"
---

<p><code>virtio</code> – VirtIO Device Support</p> <h2>SYNOPSIS</h2>
<p>To compile VirtIO device support into the kernel, place the following lines in your kernel configuration file:</p><p>device virtio device virtio_pci</p><p>Alternatively, to load VirtIO support as modules at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>virtio_load="YES"
virtio_pci_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>VirtIO is a specification for para-virtualized I/O in a virtual machine (VM). Traditionally, the hypervisor emulated real devices such as an Ethernet interface or disk controller to provide the VM with I/O. This emulation is often inefficient.</p>
<p>VirtIO defines an interface for efficient I/O between the hypervisor and VM. The <code>virtio</code> module provides a shared memory transport called a virtqueue. The virtio_pci device driver represents an emulated PCI device that the hypervisor makes available to the VM. This device provides the probing, configuration, and interrupt notifications needed to interact with the hypervisor. FreeBSD supports the following VirtIO devices:</p>
<dl> 
<dt><code>Ethernet</code></dt> 
<dd>An emulated Ethernet device is provided by the vtnet(4) device driver.</dd> 
<dt><code>Block</code></dt> 
<dd>An emulated disk controller is provided by the virtio_blk(4) device driver.</dd> 
<dt><code>SCSI</code></dt> 
<dd>An emulated SCSI HBA is provided by the virtio_scsi(4) device driver.</dd> 
<dt><code>Balloon</code></dt> 
<dd>A pseudo-device to allow the VM to release memory back to the hypervisor is provided by the virtio_balloon(4) device driver.</dd>
</dl> <h2>SEE ALSO</h2>
<p>virtio_balloon(4), virtio_blk(4), virtio_console(4), virtio_scsi(4), vtnet(4)</p> <h2>HISTORY</h2>
<p>Support for VirtIO first appeared in FreeBSD 9.0.</p> <h2>AUTHORS</h2>
<p>FreeBSD support for VirtIO was first added by Bryan Venteicher &lt;<a href="mailto:bryanv@FreeBSD.org">bryanv@FreeBSD.org</a>&gt;.</p>
