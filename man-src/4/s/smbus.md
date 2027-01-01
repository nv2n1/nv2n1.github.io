---
title: "smbus(4)"
name: "smbus"
section: "4"
letter: "s"
url: "/docs/linux/man/4-smbus/"
description: "smbus – System Management Bus"
---

<p><code>smbus</code> – System Management Bus</p> <h2>SYNOPSIS</h2>
<p>device smbus</p><p>device iicsmb device bktr</p><h2>DESCRIPTION</h2>
<p>The <i>smbus</i> system provides a uniform, modular and architecture-independent system for the implementation of drivers to control various SMB devices and to utilize different SMB controllers (I2C, PIIX4, Brooktree848, vm86...).</p> <h2>System Management Bus</h2>
<p>The <i>System Management Bus</i> is a two-wire interface through which simple power-related chips can communicate with rest of the system. It uses I2C as its backbone (see iicbus(4)).</p>
<p>A system using SMB passes messages to and from devices instead of tripping individual control lines.</p>
<p>With the SMBus, a device can provide manufacturer information, tell the system what its model/part number is, save its state for a suspend event, report different types of errors, accept control parameters, and return its status.</p>
<p>The SMBus may share the same host device and physical bus as ACCESS bus components provided that an appropriate electrical bridge is provided between the internal SMB devices and external ACCESS bus devices.</p> <h2>SEE ALSO</h2>
<p>bktr(4), iicbus(4), iicsmb(4), smb(4)</p>
<p><cite>The SMBus specification, <a href="http://www.smbus.org/specs/">http://www.smbus.org/specs/</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>smbus</code> manual page first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Nicolas Souchu.</p>
