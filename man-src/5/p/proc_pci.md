---
title: "proc_pci(5)"
name: "proc_pci"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pci/"
description: "/proc/pci – PCI devices"
---

<p>/proc/pci – PCI devices</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/pci</i></dt> 
<dd>This is a listing of all PCI devices found during kernel initialization and their configuration.</dd>
<dd>This file has been deprecated in favor of a new <i>/proc</i> interface for PCI (<i>/proc/bus/pci</i>). It became optional in Linux 2.2 (available with <b>CONFIG_PCI_OLD_PROC</b> set at kernel compilation). It became once more nonoptionally enabled in Linux 2.4. Next, it was deprecated in Linux 2.6 (still available with <b>CONFIG_PCI_LEGACY_PROC</b> set), and finally removed altogether since Linux 2.6.17.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
