---
title: "if_rtwn_pci(4)"
name: "if_rtwn_pci"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_rtwn_pci/"
description: "rtwn_pci – Realtek PCI device glue"
---

<p><code>rtwn_pci</code> – Realtek PCI device glue</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device rtwn device rtwn_pci device pci device wlan</p><h2>DESCRIPTION</h2>
<p>The <code>rtwn_pci</code> driver supports PCIe wireless network devices based on the Realtek RTL8188CE/RTL8188EE chipsets.</p>
<p>Both RTL8188CE and RTL8188EE are highly integrated 802.11n adapters that combines a MAC, a 1T1R capable baseband and an RF in a single chip. They are operate in the 2GHz spectrum only.</p> <h2>SEE ALSO</h2>
<p>pci(4), rtwn(4), rtwn_usb(4), rtwnfw(4)</p>
