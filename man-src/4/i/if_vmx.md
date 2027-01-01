---
title: "if_vmx(4)"
name: "if_vmx"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_vmx/"
description: "vmx – VMware VMXNET3 Virtual Interface Controller device"
---

<p><code>vmx</code> – VMware VMXNET3 Virtual Interface Controller device</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device iflib device vmx</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_vmx_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>vmx</code> driver provides support for the VMXNET3 virtual NIC available in virtual machines by VMware. It appears as a simple Ethernet device but is actually a virtual network interface to the underlying host operating system.</p>
<p>This driver supports the <code>VMXNET3</code> driver protocol, as an alternative to the emulated pcn(4), em(4) interfaces also available in the VMware environment. The <code>vmx</code> driver is optimized for the virtual machine, it can provide advanced capabilities depending on the underlying host operating system and the physical network interface controller of the host. The <code>vmx</code> driver supports features like multiqueue support, IPv6 checksum offloading, MSI/MSI-X support and hardware VLAN tagging in VMware's VLAN Guest Tagging (VGT) mode.</p>
<p>The <code>vmx</code> driver supports VMXNET3 VMware virtual NICs provided by the virtual machine hardware version 7 or newer, as provided by the following products:</p>

<ul> <li>VMware ESX/ESXi 4.0 and newer</li> <li>VMware Server 2.0 and newer</li> <li>VMware Workstation 6.5 and newer</li> <li>VMware Fusion 2.0 and newer</li>
</ul>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>MULTIPLE QUEUES</h2>
<p>The <code>vmx</code> driver supports multiple transmit and receive queues. Multiple queues are only supported by certain VMware products, such as ESXi. The number of queues allocated depends on the presence of MSI-X, the number of configured CPUs, and the tunables listed below. FreeBSD does not enable MSI-X support on VMware by default. The <var>hw.pci.honor_msi_blacklist</var> tunable must be disabled to enable MSI-X support.</p> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.vmx.txnqueue</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.vmx.</var><var>X</var><var>.txnqueue</var></dt> 
<dd>Maximum number of transmit queues allocated by default by the driver. The default value is 8. The maximum supported by the VMXNET3 virtual NIC is 8.</dd> 
<dt><var>hw.vmx.rxnqueue</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.vmx.</var><var>X</var><var>.rxnqueue</var></dt> 
<dd>Maximum number of receive queues allocated by default by the driver. The default value is 8. The maximum supported by the VMXNET3 virtual NIC is 16.</dd> 
<dt><var>hw.vmx.txndesc</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.vmx.</var><var>X</var><var>.txndesc</var></dt> 
<dd> <p>Number of transmit descriptors allocated by the driver. The default value is 512. The value must be a multiple of 32, and the maximum is 4096.</p> </dd> 
<dt><var>hw.vmx.rxndesc</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.vmx.</var><var>X</var><var>.rxndesc</var></dt> 
<dd> <p>Number of receive descriptors per ring allocated by the driver. The default value is 256. The value must be a multiple of 32, and the maximum is 2048. There are two rings so the actual usage is doubled.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following entry must be added to the VMware configuration file to provide the <code>vmx</code> device:</p> <pre>ethernet0.virtualDev = &quot;vmxnet3&quot;</pre> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), em(4), netintro(4), ng_ether(4), pcn(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>vmx</code> driver was ported from OpenBSD and significantly rewritten by Bryan Venteicher &lt;<a href="mailto:bryanv@freebsd.org">bryanv@freebsd.org</a>&gt;. The OpenBSD driver was written by Tsubai Masanari.</p>
