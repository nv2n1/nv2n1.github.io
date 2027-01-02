---
title: "ao-usbtrng(1)"
name: "ao-usbtrng"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-usbtrng/"
description: "ao-usbtrng – dump random numbers from USBtrng"
---

<p>ao-usbtrng – dump random numbers from USBtrng</p> <h2>SYNOPSIS</h2>
<pre><code>ao-usbtrng [OPTION...] [KBYTES]</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-usbtrng</i> dumps random numbers from a USBtrng device. If provided KBYTES specifies the number of 1024 byte blocks to produce on standard output. Without KBYTES <i>ao-usbtrng</i> produces random bytes continuously until killed.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v, --verbose</dt> 
<dd>increase verbosity</dd> 
<dt>-T, -tty=TTYDEVICE</dt> 
<dd>This selects which tty device the debugger uses to communicate with the target device. The special name 'BITBANG' directs ao-dbg to use the cp2103 connection, otherwise this should be a usb serial port connected to a suitable cc1111 debug node.</dd> 
<dt>-D, --device=ALTOSDEVICE</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>usbtrng:2 <br/> usbtrng <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl> <h2>USAGE</h2>
<p><i>ao-usbtrng</i> opens the target device and reads the specified number of KBYTES of random data.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
