---
title: "proc_bus(5)"
name: "proc_bus"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_bus/"
description: "/proc/bus/ – installed buses"
---

<p>/proc/bus/ – installed buses</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/bus/</i></dt> 
<dd>Contains subdirectories for installed buses.</dd> 
<dt><i>/proc/bus/pccard/</i></dt> 
<dd>Subdirectory for PCMCIA devices when <b>CONFIG_PCMCIA</b> is set at kernel compilation time.</dd> 
<dt><i>/proc/bus/pccard/drivers</i></dt> 
 
<dt><i>/proc/bus/pci/</i></dt> 
<dd>Contains various bus subdirectories and pseudo-files containing information about PCI buses, installed devices, and device drivers. Some of these files are not ASCII.</dd> 
<dt><i>/proc/bus/pci/devices</i></dt> 
<dd>Information about PCI devices. They may be accessed through <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8) and <b><a href="/docs/linux/man/8-setpci/">setpci</a></b>(8).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
