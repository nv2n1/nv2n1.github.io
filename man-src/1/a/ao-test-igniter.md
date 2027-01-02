---
title: "ao-test-igniter(1)"
name: "ao-test-igniter"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-test-igniter/"
description: "ao-test-igniter – test AltOS flight computer igniters"
---

<p>ao-test-igniter – test AltOS flight computer igniters</p> <h2>SYNOPSIS</h2>
<pre><code>ao-test-igniter [-T tty-device] [--tty tty-device] [-D altos-device] [--device altos-device] igniter-name...</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-test-igniter</i> test the status and then fires the specified igniters on the target device</p> <h2>OPTIONS</h2>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device the debugger uses to communicate with the target device. The special name 'BITBANG' directs ao-dbg to use the cp2103 connection, otherwise this should be a usb serial port connected to a suitable cc1111 debug node.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>TeleMega:2 <br/> TeleMega <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl> <h2>USAGE</h2>
<p><i>ao-test-igniter</i> opens the target device, lists the available igniter and then fires the specified ones. And error occurrs if any of the specified igniters is not present or not ready.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
