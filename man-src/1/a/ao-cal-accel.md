---
title: "ao-cal-accel(1)"
name: "ao-cal-accel"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-cal-accel/"
description: "ao-cal-accel – Calibrate AltOS flight computer accelerometers"
---

<p>ao-cal-accel – Calibrate AltOS flight computer accelerometers</p> <h2>SYNOPSIS</h2>
<pre><code>ao-cal-accel [-T tty-device] [--tty tty-device] [-D altos-device] [--device altos-device]</code></pre><h2>DESCRIPTION</h2>
<p><i>ao-cal-accel</i> drives the built-in accelerometer calibration and validates the results.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device the debugger uses to communicate with the target device. The special name 'BITBANG' directs ao-dbg to use the cp2103 connection, otherwise this should be a usb serial port connected to a suitable cc1111 debug node.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>TeleMega:2 <br/> TeleMega <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl> <h2>USAGE</h2>
<p><i>ao-cal-accel</i> opens the target device, executes the accelerometer calibration command, verifies that it executed correctly, then shows the resulting calibration values and saves them to configuration memory.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
